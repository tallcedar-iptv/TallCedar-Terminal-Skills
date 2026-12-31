// The terminal's extension with pi's own code: its loader, its input line, its editor, and one run of pi itself
// against a made-up AI service and web server on this PC. No key, nothing goes online.
// Run: node --test tests/terminal.test.mjs   (OT24_PI: pi's package folder, when it is not found)
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { createRequire } from "node:module";
import { homedir, tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { after, before, test } from "node:test";
import { crc32, deflateSync } from "node:zlib";
import { fileURLToPath, pathToFileURL } from "node:url";

const REPO = join(dirname(fileURLToPath(import.meta.url)), "..");
const EXT = join(REPO, "terminal", "extension");

function findPi() {
	const managed = join(homedir(), ".pi", "agent", "install");
	const tail = ["node_modules", "@earendil-works", "pi-coding-agent"];
	const places = [process.env.OT24_PI];
	try { places.push(join(managed, "releases", readFileSync(join(managed, "current-version"), "utf8").trim(), ...tail)); } catch { /* not managed */ }
	places.push(join(process.env.APPDATA ?? "", "npm", ...tail), "/usr/lib/" + tail.join("/"), "/usr/local/lib/" + tail.join("/"));
	return places.find((p) => p && existsSync(join(p, "dist", "index.js")));
}

const PI = findPi();
const skip = PI ? false : "pi is not installed here";
const work = mkdtempSync(join(tmpdir(), "tc-"));
const photos = join(work, "photos");
process.env.TALLCEDAR_PHOTOS = photos;
/** A small real picture: pi opens it before it sends it. */
function png() {
	const chunk = (type, data) => {
		const body = Buffer.concat([Buffer.from(type), data]), ends = Buffer.alloc(8);
		ends.writeUInt32BE(data.length, 0);
		ends.writeUInt32BE(crc32(body), 4);
		return Buffer.concat([ends.subarray(0, 4), body, ends.subarray(4)]);
	};
	const head = Buffer.from([0, 0, 0, 4, 0, 0, 0, 4, 8, 2, 0, 0, 0]);
	return Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]), chunk("IHDR", head),
		chunk("IDAT", deflateSync(Buffer.alloc(4 * (1 + 4 * 3)))), chunk("IEND", Buffer.alloc(0))]);
}
const PNG = png();

let jiti, mod, pics, web, base, asked = [];

before(async () => {
	if (!PI) return;
	const need = createRequire(join(PI, "package.json"));
	const { createJiti } = await import(pathToFileURL(need.resolve("jiti")));
	const tui = pathToFileURL(join(PI, "..", "pi-tui", "dist", "index.js")).href;
	jiti = createJiti(import.meta.url, {
		alias: {
			"@earendil-works/pi-coding-agent": join(PI, "dist", "index.js"),
			"@earendil-works/pi-tui": fileURLToPath(tui),
			typebox: need.resolve("typebox"),
		},
	});
	mod = await jiti.import(join(EXT, "tallcedar.ts"));
	pics = await jiti.import(join(EXT, "pictures.ts"));
	web = createServer((req, res) => {
		asked.push(req.url);
		const go = (status, headers, body) => { res.writeHead(status, headers); res.end(body); };
		if (req.url === "/a.png" || req.url === "/b.png") return go(200, { "content-type": "image/png" }, PNG);
		if (req.url === "/page") return go(200, { "content-type": "text/html" },
			'<meta property="og:image" content="/a.png"><img src="/b.png" alt="Away\u001b[31m jersey"><img src="/logo.svg"><img src="/x.png" width="16"><script>"<img src=/c.png>"</script>');
		if (req.url === "/empty") return go(200, { "content-type": "text/html" }, "<p>nothing</p>");
		if (req.url === "/no") return go(403, {}, "go away");
		if (req.url === "/liar.png") return go(200, { "content-type": "image/png" }, "not a picture");
		if (req.url === "/big.png") return go(200, { "content-type": "image/png", "content-length": String(11 << 20) }, undefined);
		if (req.url === "/endless.png") { res.writeHead(200, { "content-type": "image/png" }); for (let i = 0; i < 11; i++) res.write(Buffer.alloc(1 << 20)); return res.end(); }
		if (req.url === "/loop") return go(302, { location: "/loop" });
		if (req.url === "/inward") return go(302, { location: "http://10.1.2.3/a.png" });
		if (req.url === "/slow") return;
		go(404, {}, "");
	});
	await new Promise((r) => web.listen(0, "127.0.0.1", r));
	base = `http://127.0.0.1:${web.address().port}`;
});

after(() => {
	web?.closeAllConnections();
	web?.close();
	rmSync(work, { recursive: true, force: true });
});

/** The test's own server counts as out on the internet; everything else stays as the terminal judges it. */
async function local(run) {
	const real = pics.net.isPublic;
	pics.net.isPublic = (a) => a === "127.0.0.1" || real(a);
	try { return await run(); } finally { pics.net.isPublic = real; }
}

test("pi's own loader takes the extension", { skip }, async () => {
	const pi = await import(pathToFileURL(join(PI, "dist", "index.js")));
	const got = await pi.discoverAndLoadExtensions([join(EXT, "tallcedar.ts")], work, join(work, "agent0"));
	assert.deepEqual(got.errors, []);
	const [ext] = got.extensions;
	assert.ok(ext.handlers.has("input"));
	for (const c of ["tune", "texture", "fix", "drafts", "photo", "test", "account", "check", "help"]) assert.ok(ext.commands.has(c), c);
});

test("local and private addresses", { skip }, () => {
	for (const a of ["127.0.0.1", "10.0.0.5", "192.168.1.1", "172.31.0.1", "169.254.169.254", "100.100.0.1", "0.0.0.0", "224.0.0.1",
		"::1", "::", "fe80::1", "fd00::1", "::ffff:127.0.0.1", "::ffff:8.8.8.8", "2002:c0a8:0101::", "not-an-address"]) assert.equal(pics.isPublic(a), false, a);
	for (const a of ["8.8.8.8", "151.101.1.140", "2606:4700::1111"]) assert.equal(pics.isPublic(a), true, a);
});

test("links that are refused before anything is asked", { skip }, async () => {
	asked = [];
	for (const u of [`${base}/a.png`, "http://localhost:1/a.png", "http://[::1]/a.png", "http://2130706433/a.png", "http://0x7f.1/a.png"])
		await assert.rejects(pics.fetchLink(u), /this PC or your home network/, u);
	await assert.rejects(pics.fetchLink("file:///c:/a.png"), /Only http/);
	await assert.rejects(pics.fetchLink("http://a:b@example.com/a.png"), /name or password/);
	assert.deepEqual(asked, []);
});

test("limits and refusals", { skip }, () => local(async () => {
	assert.deepEqual((await pics.fetchLink(`${base}/a.png`)).bytes, PNG);
	await assert.rejects(pics.fetchLink(`${base}/no`), /refuses to let programs/);
	await assert.rejects(pics.fetchLink(`${base}/big.png`), /bigger than 10 MB/);
	await assert.rejects(pics.fetchLink(`${base}/endless.png`), /bigger than 10 MB/);
	await assert.rejects(pics.fetchLink(`${base}/loop`), /round too many times/);
	await assert.rejects(pics.fetchLink(`${base}/inward`), /home network/);
	await assert.rejects(pics.fetchLink(`${base}/slow`, Date.now() + 300), /too long/);
}));

test("what counts as a picture in the words", { skip }, () => {
	const dir = join(work, "My Pictures");
	mkdirSync(dir, { recursive: true });
	const file = join(dir, "old logo.png");
	writeFileSync(file, PNG);
	for (const typed of [file, `"${file}"`, `'${file}'`, `put ${file} on the ice`, file.replace(/\\/g, "/")]) {
		const [hit, more] = pics.findInText(typed);
		assert.ok(hit?.path && !more, typed);
	}
	assert.equal(pics.findInText(`${file}\n${file}`).length, 2);
	const odd = join(dir, "o'brien.png");
	writeFileSync(odd, PNG);
	assert.deepEqual(pics.findInText(`"${odd}"`), [{ typed: `"${odd}"`, path: odd, url: undefined }]);
	assert.equal(pics.findInText("C:\\nowhere\\x.png and /photo").length, 0);
	assert.deepEqual(pics.findInText("see https://example.com/a.png.").map((f) => f.url), ["https://example.com/a.png"]);
	assert.equal(pics.findInText("http://example.com/mod.cimspkg").length, 0);
});

test("the pictures a page names", { skip }, () => {
	const list = pics.picturesOnPage('<img srcset="/s.jpg 100w, /l.jpg?a=1&amp;b=2 900w"><a href="/full.webp">x</a><a href="/other">y</a>', "https://example.com/p");
	assert.deepEqual(list.map((p) => p.url), ["https://example.com/l.jpg?a=1&b=2", "https://example.com/full.webp"]);
});

/** A made-up pi around the real extension: its handlers, and what it asked the player. */
function terminal({ sees = true, answers = [] } = {}) {
	const handlers = {}, said = [], asks = [], typed = [], set = [];
	const flash = { id: "deepseek-flash", name: "Flash", provider: "deepseek", input: ["text", "image"], cost: {} };
	const pro = { id: "deepseek-v4-pro", name: "V4 Pro", provider: "deepseek", input: ["text"], cost: {} };
	const ctx = {
		hasUI: true, model: sees ? flash : pro, modelRegistry: { getAvailable: () => [pro, flash] },
		ui: {
			notify: (t) => said.push(t), setEditorText: (t) => typed.push(t),
			select: async (title, options) => { asks.push({ title, options }); const a = answers.shift(); return options.find((o) => a && o.includes(a)); },
		},
	};
	mod.default({
		on: (n, h) => (handlers[n] = h), registerTool() {}, registerCommand() {}, registerToolRenderer() {},
		setModel: async (m) => { set.push(m.id); ctx.model = m; return true; },
	});
	return { said, asks, typed, set, send: (text, source = "interactive") => handlers.input({ type: "input", text, source }, ctx) };
}

test("a dropped file goes with the message and a copy is kept", { skip }, async () => {
	const file = join(work, "crest one.png");
	writeFileSync(file, PNG);
	const t = terminal();
	const got = await t.send(`"${file}" put it on the ice`);
	assert.equal(got.action, "transform");
	assert.match(got.text, /^"crest-one\.png" put it on the ice\n\n\(My photo is saved as "crest-one\.png"\.\)$/);
	assert.deepEqual(got.images, [{ type: "image", data: PNG.toString("base64"), mimeType: "image/png" }]);
	assert.ok(existsSync(join(photos, "crest-one.png")));
	assert.match(t.said.at(-1), /^Attached: crest-one\.png/);
	assert.equal((await t.send(file, "extension")).action, "continue");
});

test("a model that cannot see: asked before anything goes", { skip }, async () => {
	const file = join(work, "p.png");
	writeFileSync(file, PNG);
	const yes = terminal({ sees: false, answers: ["Switch to Flash"] });
	assert.equal((await yes.send(file)).images.length, 1);
	assert.deepEqual(yes.set, ["deepseek-flash"]);
	assert.match(yes.asks[0].title, /V4 Pro cannot see pictures/);
	const words = await terminal({ sees: false, answers: ["words only"] }).send(file);
	assert.deepEqual(words.images, []);
	assert.match(words.text, /You cannot see it/);
	const no = terminal({ sees: false, answers: ["Do not send"] });
	assert.equal((await no.send(file)).action, "handled");
	assert.deepEqual(no.typed, [file]);
});

test("links: a picture, a page to pick from, a refusal", { skip }, () => local(async () => {
	const one = await terminal().send(`${base}/a.png`);
	assert.equal(one.images.length, 1);
	assert.match(one.text, /saved as "a\.png"/);
	const t = terminal({ answers: ["Away", "No more"] });
	const two = await t.send(`from ${base}/page please`);
	assert.equal(two.images.length, 1);
	assert.match(two.text, /^from "b\.png" please/);
	assert.ok(t.asks[0].options.every((o) => !o.includes("\u001b") && !o.includes("logo") && !o.includes("x.png") && !o.includes("c.png")));
	const none = terminal({ answers: ["None of these"] });
	assert.equal((await none.send(`${base}/page`)).action, "handled");
	for (const [path, says] of [["/no", /refuses/], ["/empty", /No pictures/], ["/liar.png", /not a PNG/]]) {
		const r = terminal();
		assert.equal((await r.send(base + path)).action, "handled", path);
		assert.match(r.said.at(-1), says, path);
		assert.deepEqual(r.typed, [base + path]);
		assert.equal((await r.send(`what is ${base}${path}`)).action, "continue", path);
	}
	asked = [];
	assert.equal((await terminal().send(`${"log line\n".repeat(200)}${base}/a.png`)).action, "continue");
	assert.deepEqual(asked, []);
}));

test("tokens and cost from pi's usage; an unknown price is said", { skip }, () => {
	const answer = (input, output, total) => ({ type: "message", message: { role: "assistant", usage: { input, output, cacheRead: 0, cacheWrite: 0, cost: { total } } } });
	assert.deepEqual(mod.spent([answer(12000, 900, 0.02), { type: "compaction", usage: answer(500, 100, 0.01).message.usage }]), { tokens: "13k in, 1.0k out", cost: "$0.03" });
	assert.equal(mod.spent([answer(10, 2, 0)]).cost, "unknown");
	assert.equal(mod.spent([answer(10, 2, 0.5), answer(10, 2, 0)]).cost, "$0.50 + unknown");
	assert.equal(mod.spent([], { cost: { input: 0, output: 0 } }).cost, "unknown");
	assert.equal(mod.spent([], { cost: { input: 1, output: 2 } }).cost, "$0");
});

test("one key deletes the paragraph, in pi's own editor, and undo brings it back", { skip }, () => {
	assert.deepEqual(mod.cutParagraph(["a", "b", "", "c", "", "d"], 3), { lines: ["a", "b", "", "d"], line: 3 });
	assert.deepEqual(mod.cutParagraph(["a", "", "c", "d"], 3), { lines: ["a"], line: 0 });
	assert.deepEqual(mod.cutParagraph(["a", ""], 1), { lines: [""], line: 0 });
	const editor = new mod.ParagraphEditor({ requestRender() {}, terminal: { rows: 40, columns: 80 } },
		{ borderColor: (s) => s, selectList: {} }, { matches: () => false });
	editor.setText("keep this\n\nthrow this\naway\n\nand keep");
	editor.handleInput("\x1b[A");
	editor.handleInput("\x1b[A");
	editor.handleInput("\x1bk");
	assert.equal(editor.getText(), "keep this\n\nand keep");
	editor.handleInput("\x1f");                              // ctrl+- ; pi also gives undo ctrl+z on Windows
	assert.equal(editor.getText(), "keep this\n\nthrow this\naway\n\nand keep");
});

test("pi itself: the picture reaches the AI, or the player is asked first", { skip, timeout: 120000 }, async () => {
	const bodies = [];
	const ai = createServer((req, res) => {
		let body = "";
		req.on("data", (d) => (body += d));
		req.on("end", () => {
			bodies.push(JSON.parse(body));
			res.writeHead(200, { "content-type": "text/event-stream" });
			const chunk = (o) => res.write(`data: ${JSON.stringify({ id: "1", object: "chat.completion.chunk", created: 0, model: "m", ...o })}\n\n`);
			chunk({ choices: [{ index: 0, delta: { role: "assistant", content: "ok" } }] });
			chunk({ choices: [{ index: 0, delta: {}, finish_reason: "stop" }], usage: { prompt_tokens: 100, completion_tokens: 5, total_tokens: 105 } });
			res.end("data: [DONE]\n\n");
		});
	});
	await new Promise((r) => ai.listen(0, "127.0.0.1", r));
	const agent = join(work, "agent");
	mkdirSync(agent, { recursive: true });
	writeFileSync(join(agent, "models.json"), JSON.stringify({ providers: { fake: {
		baseUrl: `http://127.0.0.1:${ai.address().port}/v1`, api: "openai-completions", apiKey: "not-a-key",
		models: [{ id: "blind", input: ["text"] }, { id: "seeing-flash", input: ["text", "image"] }] } } }));
	const file = join(work, "from-pi.png");
	writeFileSync(file, PNG);
	const env = { ...process.env, PI_SKIP_VERSION_CHECK: "1", OT24_APP_DIR: join(work, "app") };
	const child = spawn(process.execPath, [join(PI, "dist", "cli.js"), "--mode", "rpc", "--agent-dir", agent, "--session-dir", join(work, "sessions"),
		"--no-builtin-tools", "--no-extensions", "-e", join(EXT, "tallcedar.ts"), "--no-skills", "--no-context-files", "--no-approve",
		"--model", "fake/blind"], { cwd: work, env });
	const events = [];
	let rest = "", err = "";
	const waiting = [];
	child.stderr.on("data", (d) => (err += d));
	child.stdout.on("data", (d) => {
		const lines = (rest + d).split("\n");
		rest = lines.pop();
		for (const l of lines) {
			let e;
			try { e = JSON.parse(l); } catch { continue; }
			events.push(e);
			for (const w of [...waiting]) if (w.is(e)) { waiting.splice(waiting.indexOf(w), 1); w.done(e); }
		}
	});
	const next = (is) => new Promise((done, fail) => {
		waiting.push({ is, done });
		setTimeout(() => fail(new Error(`pi did not answer: ${err}\n${JSON.stringify(events).slice(-2000)}`)), 60000).unref();
	});
	const say = (o) => child.stdin.write(JSON.stringify(o) + "\n");
	try {
		const ask = next((e) => e.type === "extension_ui_request" && e.method === "select");
		say({ type: "prompt", message: file });
		const q = await ask;
		assert.match(q.title, /cannot see pictures/);
		assert.equal(bodies.length, 0);
		const end = next((e) => e.type === "agent_settled");
		say({ type: "extension_ui_response", id: q.id, value: q.options[0] });
		await end;
		assert.equal(bodies.at(-1).model, "seeing-flash");
		assert.match(JSON.stringify(bodies.at(-1).messages.at(-1)), /data:image\/png;base64,/);
		assert.ok(readdirSync(join(work, "photos")).includes("from-pi.png") || existsSync(join(photos, "from-pi.png")));
	} finally {
		const gone = new Promise((r) => child.once("exit", r));
		child.kill();
		await gone;
		ai.closeAllConnections();
		ai.close();
	}
});
