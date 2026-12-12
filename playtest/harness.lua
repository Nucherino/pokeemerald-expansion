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
--   script takes over, and the game's clock follows the PC's. Making them exact
--   (a reset when we connect, a fixed clock) is left for later.
--
-- WHICH mGBA
--   Needs mGBA 0.11 (a development build; playtest/setup.sh downloads it).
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
function commands.screenshot(path)
    emu:screenshot(path)
    return "ok"
end

-- savestate PATH and loadstate PATH: a full snapshot of the emulator.
-- A snapshot only works with the exact ROM that made it: after a rebuild the
-- game's code moves, and the snapshot still points at the old addresses.
function commands.savestate(path)
    return emu:saveStateFile(path) and "ok" or "err could not save state"
end

function commands.loadstate(path)
    return emu:loadStateFile(path) and "ok" or "err could not load state"
end

function commands.quit()
    reply("ok")
    quit("asked to quit")
end

-- Start a press or wait job. Returns true if frames need to run.
local function startJob(newJob)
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
