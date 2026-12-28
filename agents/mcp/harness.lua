-- harness.lua: lets a program outside mGBA play the game, one command at a time.
--
-- HOW IT FITS TOGETHER
--   mcp_server.py starts mGBA like this:
--       mgba-qt --script harness.lua game.gba
--   mGBA runs this file once when the game starts. We open a TCP server on
--   127.0.0.1 (this computer only), mcp_server.py connects, and then it sends one
--   command per line of text, for example:
--       press A 4 4          hold A for 4 frames, then let go for 4 frames
--       read 2031b8c 100     read 100 bytes of memory, sent back as hex
--   Every command gets exactly one reply line: "ok ..." or "err ...".
--
-- LOCKSTEP
--   The game only moves while a command is running. Between commands, this script
--   holds mGBA inside a frame callback (see onFrame) and waits for the next line.
--   So the game is frozen while an agent thinks and uses no CPU.
--   Runs are close to repeatable, but not exactly: a few frames pass before this
--   script takes over, and the game's clock follows the PC's. "reset" takes away the
--   first (agents/sim/sim.py uses it); a fixed clock is left for later.
--
-- WHICH mGBA
--   Needs mGBA 0.11 (a development build; agents/mcp/setup.sh downloads it).
--   mGBA 0.10, the version in Ubuntu's apt, can't load a script from the command line.
--   API reference: https://mgba.io/docs/scripting.html

-- The port comes from mcp_server.py, so several copies of mGBA can run at once.
-- os.getenv is part of Lua's standard library, which mGBA loads.
local PORT = tonumber(os.getenv("HARNESS_PORT") or "8888")

-- If nobody connects within this time, quit instead of waiting forever.
local CONNECT_TIMEOUT_MS = 30000

-- Button names and their bit numbers in the GBA's key register.
-- C.GBA_KEY is a table mGBA provides: C.GBA_KEY.A is 0, C.GBA_KEY.B is 1, and so on.
local KEYS = {
    A = C.GBA_KEY.A, B = C.GBA_KEY.B, SELECT = C.GBA_KEY.SELECT, START = C.GBA_KEY.START,
    RIGHT = C.GBA_KEY.RIGHT, LEFT = C.GBA_KEY.LEFT, UP = C.GBA_KEY.UP, DOWN = C.GBA_KEY.DOWN,
    R = C.GBA_KEY.R, L = C.GBA_KEY.L,
}

local server        -- the listening socket
local client        -- the connection from mcp_server.py
local buffer = ""   -- text received but not yet split into lines
local heldKeys = 0  -- the buttons the game sees right now, as a bitmask
local job = nil     -- the press or wait that is running frames, or nil

-- Messages go to stderr, which mcp_server.py saves as runs/<name>/mgba.log.
local function log(message)
    io.stderr:write("harness: " .. message .. "\n")
    io.stderr:flush()
end

local function quit(message)
    log(message)
    os.exit(0)
end

-- Block until `sock` has something to read, for at most `ms` milliseconds.
-- Returns true if it does. mGBA's public socket API never blocks, so we use the
-- object underneath it (sock._s), whose select() takes a timeout.
local function waitReadable(sock, ms)
    local status = sock._s:select(ms)
    if status < 0 then
        quit("socket error")
    end
    return status > 0
end

-- Wait for mcp_server.py to connect.
local function acceptClient()
    local waited = 0
    while not waitReadable(server, 100) do
        waited = waited + 100
        if waited >= CONNECT_TIMEOUT_MS then
            quit("nobody connected within " .. CONNECT_TIMEOUT_MS / 1000 .. " seconds")
        end
    end
    local err
    client, err = server:accept()
    if not client then
        quit("accept failed: " .. tostring(err))
    end
    log("connected")
end

-- Return the next line of text from the client, blocking until one arrives.
-- TCP delivers a stream of bytes, not lines: one receive can hold half a line
-- or three lines, so we keep a buffer and cut it at each "\n".
local function readLine()
    while true do
        local newline = buffer:find("\n", 1, true)
        if newline then
            local line = buffer:sub(1, newline - 1)
            buffer = buffer:sub(newline + 1)
            return line
        end
        if waitReadable(client, 1000) then
            local data = client:receive(4096)
            if not data then
                -- Readable but empty means mcp_server.py hung up (or crashed),
                -- so this copy of mGBA has no one to play for.
                quit("client disconnected")
            end
            buffer = buffer .. data
        end
    end
end

-- Send one reply line. send() may take only part of the text, so loop until all of it is gone.
local function reply(text)
    local data = text .. "\n"
    local sent = 0
    while sent < #data do
        local last, err = client:send(data, sent + 1) -- returns the index of the last byte sent
        if last then
            sent = last
        elseif err ~= socket.ERRORS.AGAIN then -- AGAIN only means "the network buffer is full, retry"
            quit("send failed: " .. tostring(err))
        end
    end
end

-- Split "a b c" into {"a", "b", "c"}.
local function words(text)
    local list = {}
    for word in text:gmatch("%S+") do
        list[#list + 1] = word
    end
    return list
end

-- Turn "A" or "B+LEFT" into a bitmask of buttons.
local function parseButtons(names)
    local mask = 0
    for name in names:gmatch("[^+]+") do
        local bit = KEYS[name:upper()]
        if not bit then
            error("unknown button " .. name, 0) -- 0: no file and line number in the message
        end
        mask = mask | (1 << bit)
    end
    return mask
end

-- A frame count from a command, or `default` if it's missing.
local function count(text, default)
    local n = math.tointeger(tonumber(text or default))
    if not n or n < 0 then
        error("not a frame count: " .. tostring(text), 0)
    end
    return n
end

-- Bytes to text: "\x0a\xff" becomes "0aff".
local function toHex(bytes)
    return (bytes:gsub(".", function(c) return string.format("%02x", c:byte()) end))
end

-- THE COMMANDS
-- Each one receives the rest of its line as text.
-- A command that finishes at once returns its reply.
-- A command that needs frames to pass returns a job: a table with the buttons
-- to hold, how many frames to hold them, and how many frames to wait after.
local commands = {}

function commands.ping()
    return "ok pong"
end

-- The number of frames since the game started.
function commands.frame()
    return "ok " .. emu:currentFrame()
end

-- press BUTTONS HOLD RELEASE: e.g. "press A 4 4".
-- regs: where the game's code is right now (pc, lr and the return addresses on its stack), to find a loop the
-- game never leaves: resolve the addresses with pokeemerald.map (Dec 20: a freeze on Routes 120 and 121).
function commands.regs()
    -- Between frames the CPU is in an interrupt with its own stack, so scan the game's main stack (it ends at 0x03007F00).
    local out = { string.format("ok pc=%08x lr=%08x", emu:readRegister("pc"), emu:readRegister("lr")) }
    for sp = 0x03007A00, 0x03007F9C, 4 do
        local word = emu:read32(sp)
        if word >= 0x08000000 and word < 0x0A000000 and #out < 60 then
            out[#out + 1] = string.format("%08x", word)
        end
    end
    return table.concat(out, " ")
end

function commands.press(args)
    local w = words(args)
    return { keys = parseButtons(w[1] or ""), hold = count(w[2], 4), release = count(w[3], 4) }
end

-- wait FRAMES: let the game run with no buttons held. 60 frames is one second.
function commands.wait(args)
    return { keys = 0, hold = 0, release = count(args ~= "" and args or nil, 1) }
end

-- read ADDRESS LENGTH: ADDRESS in hex, e.g. "read 2031b8c 100".
-- emu:readRange reads through the GBA's memory map, so RAM and ROM both work.
function commands.read(args)
    local w = words(args)
    return "ok " .. toHex(emu:readRange(tonumber(w[1], 16), tonumber(w[2])))
end

-- write ADDRESS HEX: e.g. "write 2031b8c 0aff" writes two bytes.
function commands.write(args)
    local w = words(args)
    local address = tonumber(w[1], 16)
    local offset = 0
    for byte in (w[2] or ""):gmatch("%x%x") do
        emu:write8(address + offset, tonumber(byte, 16))
        offset = offset + 1
    end
    return "ok"
end

-- until ADDRESS VALUE MAX [BUTTONS]: run until the byte at ADDRESS (hex) equals VALUE, or MAX frames
-- have passed, tapping BUTTONS all the while (e.g. B to move text along). One command instead of
-- thousands of short presses.
commands["until"] = function(args)
    local w = words(args)
    return { keys = 0, hold = 0, release = count(w[3], 600), address = tonumber(w[1], 16), value = tonumber(w[2]),
             tap = w[4] and parseButtons(w[4]) or 0 }
end

-- screenshot PATH: saves the last finished frame as a PNG file.
-- ADDRESSES THAT MOVE
-- The commands below take a "place": a hex address ("2001610"), or "*ADDRESS+OFFSET" for a value the
-- game keeps behind a pointer ("*300505c+4": read the pointer at 300505c, then add 4). The save data
-- is like that: the game moves it around in memory, so the pointer is followed again on every frame.
local function place(spec)
    local pointer, offset = spec:match("^%*(%x+)%+?(%x*)$")
    if pointer then
        pointer, offset = tonumber(pointer, 16), tonumber(offset, 16) or 0
        return function() return emu:read32(pointer) + offset end
    end
    local address = tonumber(spec, 16)
    if not address then
        error("not a place: " .. spec, 0)
    end
    return function() return address end
end

-- A condition is "PLACE:MASK:VALUE" (all hex): true when (byte & MASK) == VALUE. A "!" in front turns
-- it around. "3006991:02:02" is "bit 1 of that byte is set".
local function condition(spec)
    local negate, where, mask, value = spec:match("^(!?)([^:]+):(%x+):(%x+)$")
    if not where then
        error("not a condition: " .. spec, 0)
    end
    where, mask, value = place(where), tonumber(mask, 16), tonumber(value, 16)
    return function() return ((emu:read8(where()) & mask) == value) ~= (negate == "!") end
end

-- The number of the first condition that is true, or nil.
local function firstTrue(conditions)
    for i, test in ipairs(conditions) do
        if test() then
            return i
        end
    end
end

-- untilany MAX BUTTONS CONDITION...: run until one of the conditions is true or MAX frames have passed,
-- tapping BUTTONS all the while ("-" for none). Replies "ok FRAME N": N is the condition that came true,
-- 0 if time ran out. This is how the server says "press A until the text ends or a battle starts".
function commands.untilany(args)
    local w = words(args)
    local left, tap, conditions = count(w[1], 600), (w[2] and w[2] ~= "-") and parseButtons(w[2]) or 0, {}
    for i = 3, #w do
        conditions[#conditions + 1] = condition(w[i])
    end
    return { tick = function()
        local hit = firstTrue(conditions)
        left = left - 1
        if hit or left <= 0 then
            return "ok " .. emu:currentFrame() .. " " .. (hit or 0)
        end
        heldKeys = left % 8 < 4 and tap or 0
    end }
end

-- path POSITION STEPS [CONDITION...]: walk a route in one command. POSITION is the place of the player's
-- x and y (two 16-bit numbers); STEPS is a letter per tile, U D L R, with a "B" in front to run.
-- Each step holds its direction until the position changes. Replies "ok FRAME DONE WHY X Y": DONE is
-- the number of steps taken; WHY is "done", "blocked" (the position did not change for 40 frames: a wall,
-- or the game took the controls away) or "stop N" (condition N came true: a battle, a script, a new map).
-- The server works out the route; this only saves it sending one command per tile.
local STEP_KEYS = { U = "UP", D = "DOWN", L = "LEFT", R = "RIGHT" }
function commands.path(args)
    local w = words(args)
    local where, steps, conditions = place(w[1] or ""), (w[2] or ""):upper(), {}
    local run = steps:sub(1, 1) == "B" and parseButtons("B") or 0
    if run ~= 0 then
        steps = steps:sub(2)
    end
    if steps == "" or steps:find("[^UDLR]") then
        error("steps must be letters U D L R: " .. steps, 0)
    end
    for i = 3, #w do
        conditions[#conditions + 1] = condition(w[i])
    end
    local function position()
        return emu:read16(where()), emu:read16(where() + 2)
    end
    local step, waited, settle = 1, 0, nil
    local fromX, fromY = position()
    local function finish(why)
        local x, y = position()
        heldKeys = 0
        return string.format("ok %d %d %s %d %d", emu:currentFrame(), step - 1, why, x, y)
    end
    return { tick = function()
        local hit = firstTrue(conditions)
        if hit then
            return finish("stop " .. hit)
        end
        if settle then -- the last step's walking animation is still playing
            settle = settle - 1
            return settle <= 0 and finish("done") or nil
        end
        local x, y = position()
        if x ~= fromX or y ~= fromY then
            step, waited, fromX, fromY = step + 1, 0, x, y
            if step > #steps then
                heldKeys, settle = 0, 16
                return
            end
        else
            waited = waited + 1
            if waited > 40 then -- 8 frames to turn and 16 to walk a tile would have been enough
                return finish("blocked")
            end
        end
        heldKeys = parseButtons(STEP_KEYS[steps:sub(step, step)]) | run
    end }
end

-- THE EVENT LOG
-- watch PLACE LENGTH LABEL: from now on, whenever those bytes change while the game runs, add a line
-- "FRAME LABEL OLD NEW" to the event log. The server watches things like "in a battle" and the badges,
-- and gets the time of every fight and badge without asking after each button press.
-- eventlog PATH: the file the lines go to. Each line is written to disk at once, so a crash loses nothing.
local watches, eventFile = {}, nil

function commands.eventlog(path)
    eventFile = assert(io.open(path, "a"))
    eventFile:write(emu:currentFrame() .. " start\n") -- frame numbers begin again each time mGBA starts
    eventFile:flush()
    return "ok"
end

function commands.watch(args)
    local w = words(args)
    local where, length = place(w[1] or ""), count(w[2], 1)
    watches[#watches + 1] = { where = where, length = length, label = w[3] or w[1], last = toHex(emu:readRange(where(), length)) }
    return "ok " .. watches[#watches].last
end

local function checkWatches()
    for _, watch in ipairs(watches) do
        local now = toHex(emu:readRange(watch.where(), watch.length))
        if now ~= watch.last then
            if eventFile then
                eventFile:write(string.format("%d %s %s %s\n", emu:currentFrame(), watch.label, watch.last, now))
                eventFile:flush()
            end
            watch.last = now
        end
    end
end

-- autostate PATH FRAMES: every FRAMES frames of play, save a snapshot to PATH.0 and PATH.1 in turn.
-- Two files, because a PC crash in the middle of a write leaves that file broken: the other is whole.
-- "autostate - 0" turns it off.
local autoPath, autoEvery, autoNext, autoSlot = nil, 0, 0, 0

function commands.autostate(args)
    local w = words(args)
    autoEvery = count(w[2], 0)
    autoPath = autoEvery > 0 and w[1] or nil
    autoNext = emu:currentFrame() + autoEvery
    return "ok"
end

local function checkAutostate()
    if autoPath and emu:currentFrame() >= autoNext then
        emu:saveStateFile(autoPath .. "." .. autoSlot)
        autoSlot, autoNext = 1 - autoSlot, emu:currentFrame() + autoEvery
    end
end

function commands.screenshot(path)
    emu:screenshot(path)
    return "ok"
end

-- reset: the console off and on again. Before it a few frames passed that nobody counted, after it every frame is ours.
function commands.reset()
    emu:reset()
    return "ok"
end

-- savestate PATH and loadstate PATH: a full snapshot of the emulator.
-- A snapshot only works with the exact ROM that made it: after a rebuild the
-- game's code moves, and the snapshot still points at the old addresses.
-- A snapshot holds the save file too. SAVESTATE.ALL puts it back in place. Without it (mGBA's default) mGBA works
-- on a copy and forgets which half of the save chip the game had chosen: a snapshot taken while the game was saving
-- then wrote the rest of that sector over the other save (BUG-009, "The save file is corrupted").
function commands.savestate(path)
    return emu:saveStateFile(path) and "ok" or "err could not save state"
end

function commands.loadstate(path)
    return emu:loadStateFile(path, C.SAVESTATE.ALL) and "ok" or "err could not load state"
end

function commands.quit()
    reply("ok")
    quit("asked to quit")
end

-- Start a press or wait job. Returns true if frames need to run.
local function startJob(newJob)
    if newJob.tick then -- untilany and path decide for themselves, frame by frame, when they are done
        job = newJob
        return true
    end
    newJob.left = newJob.hold + newJob.release
    if newJob.left == 0 then
        return false
    end
    job = newJob
    heldKeys = job.hold > 0 and job.keys or 0
    return true
end

-- THE MAIN LOOP
-- mGBA calls this at the end of every frame. While a job runs, it counts frames
-- and returns at once so the next frame can run. When no job is running, it
-- waits here, reading and answering commands, until one needs frames to pass.
local function onFrame()
    if not client then
        acceptClient()
    end

    if job then
        checkWatches()
        checkAutostate()
    end
    if job and job.tick then
        local result = job.tick()
        if not result then
            return -- more frames to run
        end
        job, heldKeys = nil, 0
        reply(result)
    elseif job then
        job.left = job.left - 1
        if job.address and emu:read8(job.address) == job.value then
            job.left = 0 -- an "until" job: the byte it was waiting for arrived
        end
        if job.left <= job.release then
            heldKeys = 0 -- the hold part is over: let go of the buttons
        end
        if job.address and job.left > 0 then
            heldKeys = job.left % 8 < 4 and job.tap or 0 -- tap: 4 frames down, 4 frames up
        end
        if job.left > 0 then
            return -- more frames to run
        end
        job = nil
        reply("ok " .. emu:currentFrame())
    end

    while true do
        local line = readLine()
        local name, rest = line:match("^(%S+)%s*(.-)%s*$")
        local handler = name and commands[name]
        if not handler then
            reply("err unknown command: " .. line)
        else
            -- pcall ("protected call") catches errors, so a bad command
            -- becomes an "err" reply instead of stopping the script.
            local ok, result = pcall(handler, rest)
            if not ok then
                reply("err " .. tostring(result))
            elseif type(result) == "table" then
                if startJob(result) then
                    return -- leave the callback so mGBA runs the frames
                end
                reply("ok " .. emu:currentFrame()) -- a job of zero frames
            else
                reply(result)
            end
        end
    end
end

-- The game reads the buttons once per frame. Setting them in this callback,
-- right as the game reads them, means a real keyboard can't overwrite ours.
callbacks:add("keysRead", function() emu:setKeys(heldKeys) end)
callbacks:add("frame", onFrame)

-- If the game crashes (jumps into nowhere), mGBA stops running frames, so a press or wait would
-- never finish. Answer it with an error that says where; look the addresses up in pokeemerald.map.
callbacks:add("crashed", function()
    local where = string.format("game crashed: pc=%08x lr=%08x", emu:readRegister("pc"), emu:readRegister("lr"))
    log(where)
    -- The return addresses still on the stack show the chain of calls that led here (resolve them with nm).
    -- A crash inside an interrupt has its own tiny stack, so scan the game's main stack (it ends at 0x03007F00).
    local sp, stack = 0x03007C00, {}
    for i = 0, 191 do
        local word = emu:read32(sp + i * 4)
        if word >= 0x08000000 and word < 0x0a000000 and word % 2 == 1 then
            stack[#stack + 1] = string.format("%08x", word)
        end
    end
    log(string.format("sp=%08x stack: %s", sp, table.concat(stack, " ")))
    if job then
        job = nil
        reply("err " .. where)
    end
end)

-- Open the server now. The first frame callback waits for the connection.
local err
server, err = socket.bind("127.0.0.1", PORT)
if not server then
    quit("could not use port " .. PORT .. ": " .. tostring(err))
end
local ok
ok, err = server:listen()
if not ok then
    quit("listen failed: " .. tostring(err))
end
log("listening on port " .. PORT)
