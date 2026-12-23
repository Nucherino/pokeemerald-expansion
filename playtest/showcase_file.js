// One file of the showcase to send by text: node playtest/showcase_file.js > Monotype.html
// iPhones open an HTML attachment in a preview that may not run scripts, so the page's script is run here for
// each of the 18 types and the results are written into the file; radio buttons and CSS pick the type, and the
// sprite sheet is inlined. Run it after regenerating showcase/data.js.
const fs = require("fs");
const dir = __dirname + "/../showcase/";
let html = fs.readFileSync(dir + "index.html", "utf8");
const script = html.slice(html.lastIndexOf("<script>{") + 8, html.lastIndexOf("}</script>") + 1);

// A stand-in for the few DOM calls the page makes: innerHTML, textContent, style and a table's first tbody.
const els = {};
const el = id => els[id] || (els[id] = { innerHTML: "", textContent: "", value: "", style: { setProperty() {} }, dataset: {},
    tBodies: [{ innerHTML: "" }], querySelectorAll: () => [], addEventListener() {}, setAttribute() {} });
let type = 0;
global.window = {};
global.document = { getElementById: el, querySelectorAll: () => [], documentElement: { style: { setProperty() {} } } };
global.localStorage = { getItem: () => String(type), setItem() {} };
eval(fs.readFileSync(dir + "data.js", "utf8"));
global.MT = window.MT;
const T = eval(script.match(/const T=(\[\[.*?\]\]);/)[1]);

const PER_TYPE = ["stage", "card", "yourshead", "yourrows", "laterrows", "aidehead", "aiderows", "spots", "steps", "gymhead", "gymgrid", "rivalhead", "fights", "villaingrid",
    "leaguehead", "leaguegrid", "storybox", "bosslines", "trials"];
const TEXT = new Set(["yourshead", "aidehead", "gymhead", "rivalhead", "leaguehead", "megas"]);
const TABLES = new Set(["trials", "retypes"]);
const escape = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const content = id => TABLES.has(id) ? els[id].tBodies[0].innerHTML : TEXT.has(id) ? escape(els[id].textContent) : els[id].innerHTML;
const variants = Object.fromEntries(PER_TYPE.map(id => [id, []]));
for (type = 0; type < T.length; type++) {
    eval(script);
    for (const id of PER_TYPE) variants[id].push(content(id));
}

// Put each element's content in the page: one copy per type for those that change with it.
const fill = (id, inner) => {
    const table = new RegExp(`(<table[^>]*id="${id}"[^>]*>.*?)<tbody></tbody>`, "s");
    const other = new RegExp(`(<(\\w+)[^>]*id="${id}"[^>]*>)(.*?)(</\\2>)`, "s");
    const before = html;
    html = TABLES.has(id) ? html.replace(table, (_, a) => a + inner) : html.replace(other, (_, a, tag, old, b) => a + inner + b);
    if (html === before) throw new Error("no element " + id);
};
for (const id of PER_TYPE) {
    const tag = TABLES.has(id) ? "tbody" : TEXT.has(id) ? "span" : "div";
    fill(id, variants[id].map((inner, i) => `<${tag} class="v v${i}">${inner}</${tag}>`).join(""));
}
for (const id of ["leg", "gymnotes", "retypes", "megas", "tmrows", "evorows", "faqs"])
    fill(id, TABLES.has(id) ? `<tbody>${content(id)}</tbody>` : content(id));

// The type picker: radio buttons first in the body, so every section after them can follow the checked one.
const start = 11;
const labels = T.map((t, i) => `<label for="r${i}" style="--c:${t[1]}${/c22e28|a33ea1|735797|6f35fc|705746/.test(t[1]) ? ";--o:#fff" : ""}">${t[0]}</label>`).join("");
html = html.replace('<div class="chips" id="chips" role="group" aria-label="Choose a type"></div>', `<div class="chips">${labels}</div>`);
html = html.replace(/<label class="pick" for="gtype"[^>]*>.*?<\/label>/s, `<p>Show the guide for:</p><div class="chips">${labels}</div>`);
html = html.replace("<body>", "<body>" + T.map((t, i) => `<input type="radio" name="type" id="r${i}" class="r" aria-label="${t[0]}"${i == start ? " checked" : ""}>`).join(""));
html = html.replace(/<script\b.*?<\/script>/gs, "");
const css = [
    ".r{position:absolute;opacity:0;pointer-events:none}.v{display:none!important}",  // over `.rows div` and the like
    ":root{--cols:" + (MT.cols || 20) + "}",
    ...T.map((t, i) => `#r${i}:checked~*{--tc:${t[1]}}#r${i}:checked~* .v${i}{display:contents!important}#r${i}:checked~* tbody.v${i}{display:table-row-group!important}`
        + `#r${i}:checked~* label[for=r${i}]{outline:3px solid #fff;outline-offset:1px}body:has(#r${i}:focus-visible) label[for=r${i}]{outline:3px solid var(--acc)}`),
].join("\n");
html = html.replace("</style>", css + "\n</style>");
html = html.replace("url(sprites.png)", "url(data:image/png;base64," + fs.readFileSync(dir + "sprites.png").toString("base64") + ")");
html = html.replace('src="look.png"', 'src="data:image/png;base64,' + fs.readFileSync(dir + "look.png").toString("base64") + '"');
if (/<script|url\(sprites/.test(html)) throw new Error("a script or the sprite file is left");
process.stdout.write(html);
