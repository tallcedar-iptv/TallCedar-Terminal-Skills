/**
 * The TallCedar terminal: header, greeting, commands and plain status words.
 *
 * Overtime starts pi with this extension and nothing else (see ../launch.py). The model gets only the
 * bridge's actions (mcp__overtime__*) and `guide`, which reads Overtime's own guides (the skills and their notes,
 * .md files inside one folder) and nothing else. No shell, no file tools.
 */
import { mkdirSync, readFileSync, existsSync, readdirSync, realpathSync, renameSync, statSync, unlinkSync, writeFileSync } from "node:fs";
import { dirname, join, relative, sep } from "node:path";
import { Type } from "typebox";
import { fileURLToPath } from "node:url";
import * as piApp from "@earendil-works/pi-coding-agent";
import type { ExtensionAPI, ExtensionContext } from "@earendil-works/pi-coding-agent";
import * as piTui from "@earendil-works/pi-tui";
import { getCapabilities, Image, Text } from "@earendil-works/pi-tui";
import { fetchLink, findInText, MOST_ATTACHED, MOST_LINKS, MOST_PICTURE, MOST_TYPED, photoKind, pictureName, picturesOnPage, readPicture, type OnPage } from "./pictures.ts";

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = dirname(HERE);
const ART = JSON.parse(readFileSync(join(ROOT, "art.json"), "utf8"));
const WORDS: Record<string, string> = JSON.parse(readFileSync(join(ROOT, "words.json"), "utf8"));
const LOGO = process.env.TALLCEDAR_LOGO ?? "";
const BRIDGE = "mcp__overtime__";
const TITLE = "TallCedar Terminal";
const GUIDE = "guide";
const GUIDES = process.env.TALLCEDAR_GUIDES ?? "";   // the skills repository's top folder
const MOST = 64 * 1024;
const PHOTOS = process.env.TALLCEDAR_PHOTOS ?? "";   // where a photo the player gives is copied to
const PARAGRAPH_KEY = "alt+k";                        // pi 1.11 and 1.12 give it nothing
// The terminal's own folder in Overtime's: agent/ (pi's settings and its key file), ready.json, ask.txt.
const HOME = process.env.OT24_APP_DIR ? join(process.env.OT24_APP_DIR, "terminal") : "";
const READY = HOME && join(HOME, "ready.json");      // read by Overtime: service, model, sees pictures. Never a key.
const ASK = HOME && join(HOME, "ask.txt");           // a question Overtime prepared, put in the input line once
const KEYS = HOME && join(HOME, "agent", "auth.json"); // pi's own key file (--agent-dir)

/** The model the player picked, or undefined. With no key at all pi 1.11.0 holds a stand-in of the service "unknown". */
function chosen(ctx: ExtensionContext): any {
	const m: any = ctx.model;
	return m && m.provider !== "unknown" ? m : undefined;
}

/** What the model can do, in one sentence. Exported for the tests. */
export function canDo(model: any): string {
	if (!model) return "No AI yet. Type /login to choose one and sign in.";
	return model.input?.includes("image")
		? "It can see pictures."
		: "It cannot see pictures: use another one for photos (/model switches).";
}

/** An answer that failed, in one plain sentence. Never repeats a key. Exported for the tests. */
export function inWords(error: string, service = "the AI service"): string {
	const e = String(error ?? "");
	if (/no api key|missing[^.]*key|no key|provider is not configured/i.test(e)) return `There is no key for ${service} yet. Type /login and paste your key.`;
	if (/\b40[13]\b|unauthori[sz]ed|authentication|invalid[^.]*key|incorrect[^.]*key|api key/i.test(e))
		return `The key was not accepted by ${service}. Type /login and paste it again.`;
	if (/ENOTFOUND|EAI_AGAIN|ECONNREFUSED|ECONNRESET|ETIMEDOUT|ENETUNREACH|getaddrinfo|fetch failed|network|socket hang up|connection error|timed out|terminated/i.test(e))
		return `There is no connection to ${service}. Check the internet, then try again.`;
	if (/\b402\b|insufficient|balance|billing|credit|quota/i.test(e))
		return `Your account at ${service} has no money left for this. Add some there, or pick another AI with /model.`;
	if (/\b429\b|rate limit|too many requests/i.test(e)) return `${service} is busy. Wait a minute, then try again.`;
	const said = e.replace(/\b(?:sk|pk|rk)-[A-Za-z0-9_-]{6,}/g, "<key>").replace(/\s+/g, " ").trim().slice(0, 160);
	return `The AI did not answer${said ? `: ${said}` : "."}`;
}

/** Overtime's note that the terminal works: which service and model, and whether it sees pictures. Never the key. */
export function writeReady(model: any, path = READY): void {
	if (!path || !model) return;
	const note = { service: String(model.provider ?? ""), model: String(model.id ?? model.name ?? ""), images: !!model.input?.includes("image") };
	writeFileSync(path + ".new", JSON.stringify(note));
	renameSync(path + ".new", path);
}

/** Takes the key of one service out of the terminal's own key file, and the note that it works. True when there was one. */
export function removeKey(service: string, keys = KEYS, ready = READY): boolean {
	if (ready && existsSync(ready)) unlinkSync(ready);
	if (!keys || !existsSync(keys)) return false;
	const all = JSON.parse(readFileSync(keys, "utf8") || "{}");
	if (!all || typeof all !== "object" || !(service in all)) return false;
	delete all[service];
	if (Object.keys(all).length) {
		writeFileSync(keys + ".new", JSON.stringify(all, null, 2), { mode: 0o600 });
		renameSync(keys + ".new", keys);
	} else unlinkSync(keys);
	return true;
}

/** The question Overtime prepared, once: the file is gone after this. */
export function takeAsk(path = ASK): string {
	if (!path || !existsSync(path)) return "";
	const text = readFileSync(path, "utf8").slice(0, 8000);
	unlinkSync(path);
	return text;
}

/** Money as the services count it, in dollars. */
export function money(n: number): string {
	return n >= 0.01 ? `$${n.toFixed(2)}` : n > 0 ? `$${n.toFixed(4)}` : "$0";
}

/** A count of tokens, short, the way pi writes it. */
function count(n: number): string {
	return n < 1000 ? `${n}` : n < 10000 ? `${(n / 1000).toFixed(1)}k` : n < 1000000 ? `${Math.round(n / 1000)}k` : `${(n / 1000000).toFixed(1)}M`;
}

/** Tokens and money of this talk, from the usage pi keeps with every answer. A price pi does not know is "unknown". */
export function spent(entries: any[], model?: any): { tokens: string; cost: string } {
	let read = 0, wrote = 0, known = 0, unpriced = false, any = false;
	for (const e of entries ?? []) {
		const u = e?.type === "message" && (e.message?.role === "assistant" || e.message?.role === "toolResult") ? e.message.usage : e?.usage;
		if (!u) continue;
		const r = (u.input || 0) + (u.cacheRead || 0) + (u.cacheWrite || 0), w = u.output || 0;
		if (!r && !w) continue;
		any = true;
		read += r;
		wrote += w;
		if (u.cost?.total > 0) known += u.cost.total;
		else unpriced = true;
	}
	if (!any && model && !(model.cost?.input > 0 || model.cost?.output > 0)) unpriced = true;
	const cost = !unpriced ? money(known) : known > 0 ? `${money(known)} + unknown` : "unknown";
	return { tokens: `${count(read)} in, ${count(wrote)} out`, cost };
}

/** The lines without the paragraph the cursor is in (lines between empty ones), and where the cursor goes. */
export function cutParagraph(lines: string[], at: number): { lines: string[]; line: number } {
	const full = (i: number) => !!lines[i]?.trim();
	let i = at;
	while (i > 0 && !full(i)) i--;                         // on an empty line: the paragraph above, else the one below
	while (i < lines.length - 1 && !full(i)) i++;
	if (!full(i)) return { lines: [""], line: 0 };
	let from = i, to = i + 1;
	while (full(from - 1)) from--;
	while (full(to)) to++;
	while (to < lines.length && !full(to)) to++;
	if (to === lines.length) while (from > 0 && !full(from - 1)) from--;
	const left = [...lines.slice(0, from), ...lines.slice(to)];
	return { lines: left.length ? left : [""], line: Math.min(from, Math.max(0, left.length - 1)) };
}

/** pi's input line, with one key more. Looked up and not imported by name: without it the terminal still starts. */
const BaseEditor: any = (piApp as any).CustomEditor;
export const ParagraphEditor: any = BaseEditor && class extends BaseEditor {
	handleInput(data: string): void {
		const me: any = this;
		if (!(piTui as any).matchesKey(data, PARAGRAPH_KEY) || !me.getText()) return super.handleInput(data);
		me.pushUndoSnapshot?.();                           // pi's undo brings the paragraph back
		const cut = cutParagraph(me.state.lines, me.state.cursorLine);
		me.state.lines = cut.lines;
		me.state.cursorLine = cut.line;
		me.setCursorCol(cut.line === cut.lines.length - 1 ? cut.lines[cut.line].length : 0);
		me.onChange?.(me.getText());
		me.tui.requestRender();
	}
};

/** Keeps a picture's copy where Overtime's actions find it by its name. */
function keep(name: string, bytes: Buffer, folder = PHOTOS): void {
	if (folder) { mkdirSync(folder, { recursive: true }); writeFileSync(join(folder, name), bytes); }
}

/** Copies the photo the player named and returns it for the model. Throws one plain sentence. Exported for the tests. */
export function takePhoto(typed: string, folder = PHOTOS): { name: string; data: string; mimeType: string; words: string } {
	const m = typed.trim().match(/^"([^"]+)"\s*(.*)$/s) ?? typed.trim().match(/^(.+?\.(?:png|jpe?g|webp))(?:\s+(.*))?$/is);
	if (!m) throw new Error('Give the photo\'s path, for example: /photo "C:\\Pictures\\logo.png" put it on the ice');
	const [, path, words = ""] = m;
	if (!existsSync(path) || !statSync(path).isFile()) throw new Error(`There is no photo at ${path}`);
	if (statSync(path).size > MOST_PICTURE) throw new Error("That photo is bigger than 10 MB. Save a smaller copy first.");
	const bytes = readFileSync(path), mimeType = photoKind(bytes);
	if (!mimeType) throw new Error("That file is not a PNG, JPG or WebP picture.");
	const file = pictureName(path, mimeType);
	keep(file, bytes, folder);
	return { name: file, data: bytes.toString("base64"), mimeType, words };
}

function guideFiles(): string[] {
	if (!GUIDES || !existsSync(GUIDES)) return [];
	const out: string[] = [];
	const walk = (d: string) => {
		for (const e of readdirSync(d, { withFileTypes: true })) {
			if (e.name.startsWith(".") || e.isSymbolicLink()) continue;
			const p = join(d, e.name);
			if (e.isDirectory()) walk(p);
			else if (e.name.endsWith(".md")) out.push(relative(GUIDES, p).split(sep).join("/"));
		}
	};
	walk(GUIDES);
	return out.sort();
}

/** Reads one guide by its path from the repository's top, or by a file name that only one guide has. */
export function readGuide(path: string): string {
	const files = guideFiles();
	if (!files.length) return "No guides are installed with Overtime.";
	const want = (path ?? "").trim().replace(/\\/g, "/").replace(/^\.\//, "");
	let hit = files.find((f) => f === want);
	if (!hit) {
		const same = files.filter((f) => f.split("/").pop() === want.split("/").pop());
		if (same.length === 1) hit = same[0];
	}
	if (!hit) return `No guide called "${want}". The guides are:\n${files.join("\n")}`;
	const real = realpathSync(join(GUIDES, hit));
	if (!real.startsWith(realpathSync(GUIDES) + sep) || statSync(real).size > MOST) return "That guide cannot be read.";
	return `DATA (an Overtime guide, ${hit}):\n` + readFileSync(real, "utf8");
}

function skillList(): string {
	const lines = guideFiles().filter((f) => /^skills\/[^/]+\/SKILL\.md$/.test(f)).map((f) => {
		const text = readFileSync(join(GUIDES, f), "utf8");
		const name = text.match(/^name:\s*(.+)$/m)?.[1]?.trim() ?? f;
		const about = text.match(/^description:\s*(.+)$/m)?.[1]?.trim() ?? "";
		return `- ${name}: ${about} Read it with guide("${f}").`;
	});
	return lines.length ? lines.join("\n") : "(none installed)";
}

/** What the launcher saw before it started pi: the game build and the roster. */
function seen(): { game: string; roster: string } {
	try {
		const s = JSON.parse(process.env.TALLCEDAR_SEES ?? "{}");
		return { game: s.game || "no game found yet", roster: s.roster || "no roster found yet" };
	} catch {
		return { game: "no game found yet", roster: "no roster found yet" };
	}
}

/** True when the console cannot show colours or block letters. */
function plainConsole(): boolean {
	return process.env.TALLCEDAR_PLAIN === "1" || process.env.TERM === "dumb" || "NO_COLOR" in process.env;
}

function hex(h: string): [number, number, number] {
	return [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)) as [number, number, number];
}

/** Teal on the left to purple on the right, one colour per column. */
function gradient(line: string, width: number, colour: boolean): string {
	if (!colour) return line;
	const a = hex(ART.teal), b = hex(ART.purple);
	let out = "";
	[...line].forEach((ch, x) => {
		if (ch === " ") { out += ch; return; }
		const t = width > 1 ? x / (width - 1) : 0;
		const [r, g, bl] = a.map((v, i) => Math.round(v + (b[i] - v) * t));
		out += `\x1b[38;2;${r};${g};${bl}m${ch}`;
	});
	return out + "\x1b[39m";
}

/** The header for a window `width` columns wide. Exported for the check script. */
export function headerLines(width: number, opts: { plain: boolean; colour: boolean }): string[] {
	if (opts.plain) return [ART.plain];
	const form = width >= ART.wide.width + 2 ? ART.wide : width >= ART.narrow.width + 2 ? ART.narrow : null;
	if (!form) return [ART.plain];
	const teal = (s: string) => (opts.colour ? `\x1b[38;2;${hex(ART.teal).join(";")}m${s}\x1b[39m` : s);
	return ["", ...form.lines.map((l: string) => gradient(l, form.width, opts.colour)), teal(form.under), form.for_game];
}

/** Breaks a line at spaces so nothing is cut off in a narrow window. */
function wrap(line: string, width: number): string[] {
	if (line.length <= width || width < 20) return [line];
	const indent = line.match(/^ */)![0];
	const out: string[] = [];
	let cur = "";
	for (const word of line.trim().split(" ")) {
		if ((indent + cur + " " + word).length > width - (out.length && indent ? 10 : 0) && cur) { out.push(indent + cur); cur = word; }
		else cur = cur ? `${cur} ${word}` : word;
	}
	out.push(indent + cur);
	return out.map((l, i) => (i > 0 && indent ? indent + "          " + l.trimStart() : l));
}

function greeting(firstTime = false): string[] {
	const s = seen();
	const start = firstTime
		? [
			"To start:",
			"  /login    choose your AI service and paste its key (the key shows on screen)",
			"  /test     one short question, to see that it works",
			"",
		]
		: [];
	return [
		"",
		`Game: ${s.game}`,
		`Roster: ${s.roster}`,
		"",
		...start,
		"Things to try:",
		"  /tune     make skating feel heavier",
		"  /texture  start a new jersey design",
		"  /fix      the game crashes when a period starts",
		"  /photo    use a photo of yours",
		"  /drafts   show what I have drafted for you",
		"",
		"Drop a picture on this window, paste one (alt+v) or paste a link to it.",
		"",
		"I read and I draft. Only you apply a change, in Overtime. /help shows more.",
	];
}

/** Plain words for a bridge action, never its name. */
export function statusWords(toolName: string, args: any): string {
	if (toolName === GUIDE) return "Reading the guide";
	const name = toolName.startsWith(BRIDGE) ? toolName.slice(BRIDGE.length) : "";
	const words = WORDS[name] ?? WORDS._other;
	const q = typeof args?.words === "string" && args.words.trim() ? args.words.trim().slice(0, 40) : "";
	return q ? words.replace("{q}", q) : words.replace(" {q}", "").replace("{q} ", "");
}

const ASKS: Record<string, { about: string; ask: (a: string) => string }> = {
	tune: {
		about: "Change how the game plays, as a draft you apply",
		ask: (a) => `Help me tune NHL 24${a ? `: ${a}` : ""}. Use the tuning-coach skill and write a draft.`,
	},
	texture: {
		about: "Start or check a design folder for a texture",
		ask: (a) => `Help me with a texture design${a ? `: ${a}` : ""}. Find the slot first, then start a design folder.`,
	},
	fix: {
		about: "Find out why something does not start or crashes",
		ask: (a) => `Something is wrong${a ? `: ${a}` : ""}. Use the overtime-troubleshoot skill and read the last log.`,
	},
	drafts: {
		about: "List the drafts waiting for you in Overtime",
		ask: () => "List my drafts and say in one line what each one changes.",
	},
};

/** Puts Overtime's prepared question in the input line, not sent: the player reads it and presses Enter. */
function putInLine(ctx: ExtensionContext, text: string): void {
	const ui: any = ctx.ui;
	try {
		if (typeof ui.setEditorText !== "function") throw new Error("no input line");
		ui.setEditorText(text);
		ui.notify("Overtime wrote this question for you. Change it if you like, then press Enter to send it.", "info");
	} catch {
		ui.notify(`Overtime prepared this question. Copy it into the line below to send it:\n${text}`, "info");
	}
}

export default function (pi: ExtensionAPI) {
	// The question Overtime wrote: a link in it was not typed by the player, so it is not opened.
	let prepared = "";

	// This talk: how the AI's last run went (for /test and Overtime's note that it works).
	const talk = { cost: 0, failed: "", usedOvertime: false, testing: false, model: "" };

	/** Tokens and money of this talk, from pi's saved answers; without them, the money counted here. */
	const soFar = (ctx: ExtensionContext, m: any): { tokens: string; cost: string } => {
		const entries = (ctx as any).sessionManager?.getEntries?.();
		return entries ? spent(entries, m) : { tokens: "", cost: money(talk.cost) };
	};

	/** True when a question can be sent. Otherwise says what to do: pi's own error names files and is long. */
	const signedIn = (ctx: ExtensionContext): boolean => {
		const m: any = chosen(ctx);
		if (!m) ctx.ui.notify("Sign in first: /login", "warning");
		else if ((ctx as any).modelRegistry?.hasConfiguredAuth?.(m) === false) ctx.ui.notify(inWords("no api key", m.provider), "warning");
		else return true;
		return false;
	};

	pi.on("session_start", async (_event, ctx: ExtensionContext) => {
		talk.model = ctx.model?.id ?? "";
		if (!ctx.hasUI) return;
		if (ctx.mode === "tui" && ParagraphEditor) ctx.ui.setEditorComponent?.((tui, theme, keys) => new ParagraphEditor(tui, theme, keys));
		const ask = prepared = takeAsk();
		if (ask) {
			putInLine(ctx, ask);
			setTimeout(() => {      // pi may draw its input line after this event: put the question in again if the line is still empty
				const ui: any = ctx.ui;
				try { if (typeof ui.getEditorText === "function" && !ui.getEditorText()) ui.setEditorText?.(ask); } catch { /* said above */ }
			}, 500).unref();
		}
		const title = () => ctx.ui.setTitle(TITLE);
		title();
		if (ctx.mode !== "tui") return;
		for (const ms of [50, 500, 2000]) setTimeout(title, ms).unref();      // pi writes its own title once it is up
		ctx.ui.setFooter((_tui, theme) => ({
			render(width: number): string[] {
				const m: any = chosen(ctx), used = ctx.getContextUsage()?.percent;
				const s = soFar(ctx, m);
				const line = m ? `tokens: ${s.tokens}   cost: ${s.cost}   AI: ${m.name ?? m.id}${used ? `   memory used: ${Math.round(used)}%` : ""}   /model changes it` : "No AI yet. Type /login to choose one and sign in.";
				return [theme.fg("muted", line.slice(0, Math.max(0, width - 1)))];
			},
			invalidate() {},
		}));
		const plain = plainConsole();
		const caps = getCapabilities();
		ctx.ui.setHeader((_tui, theme) => ({
			render(width: number): string[] {
				const top =
					!plain && caps.images && LOGO && existsSync(LOGO) && width >= 40
						? new Image(readFileSync(LOGO).toString("base64"), "image/png", { fallbackColor: (s) => s },
								{ maxWidthCells: Math.min(width - 2, 100), filename: "TallCedar" }).render(width).slice()
						: headerLines(width, { plain, colour: caps.trueColor && !plain });
				const body = greeting(!!READY && !existsSync(READY)).flatMap((l) => wrap(l, width - 1).map((w) => (l.startsWith("  /") ? theme.fg("accent", w) : w)));
				return [...top, ...body];
			},
			invalidate() {},
		}));
	});

	pi.registerTool({
		name: GUIDE,
		label: "Guide",
		description: "Read one of Overtime's own guides: a skill (skills/<name>/SKILL.md) or a note it names, by its path from the guides' top folder. Reads only those .md files, nothing of the player's.",
		promptSnippet: "Read a skill or a note that a skill names",
		parameters: Type.Object({ path: Type.String({ description: "For example skills/tuning-coach/SKILL.md or knowledge/tuning/limits.md" }) }),
		async execute(_id, params) {
			return { content: [{ type: "text", text: readGuide(params.path) }], details: {} };
		},
	});

	pi.on("before_agent_start", async (event) => {
		talk.failed = "";
		talk.usedOvertime = false;
		const o: any = event.systemPromptOptions;
		if (o?.sections) {
			o.sections["overtime_skills"] = "Skills, for requests they fit. Read the skill first, then the notes it names, with the guide tool:\n" + skillList();
			return;
		}
		return { systemPrompt: event.systemPrompt + "\n\n<overtime_skills>\n" + skillList() + "\n</overtime_skills>" };
	});

	// Only the bridge's actions may run. pi starts with built-in tools off; this is a second lock.
	pi.on("tool_call", async (event) => {
		if (!event.toolName.startsWith(BRIDGE) && event.toolName !== GUIDE) {
			return { block: true, reason: "The TallCedar terminal has only Overtime's actions." };
		}
	});

	pi.on("tool_execution_start", async (event, ctx) => {
		if (ctx.hasUI) ctx.ui.setWorkingMessage(statusWords(event.toolName, event.args));
	});
	// agent_settled and not agent_end: pi tries a failed request again by itself, and only this says it is done.
	pi.on("agent_settled", async (event: any, ctx) => {
		if (ctx.hasUI) { ctx.ui.setWorkingMessage(); ctx.ui.setTitle(TITLE); }
		const testing = talk.testing;
		talk.testing = false;
		if (talk.failed) {                              // said once, in plain words, after pi's last try
			if (ctx.hasUI) ctx.ui.notify(talk.failed, "warning");
			return;
		}
		if (event?.aborted || !chosen(ctx)) return;
		if (talk.usedOvertime) {
			const first = !!READY && !existsSync(READY);
			try { writeReady(ctx.model); } catch { /* Overtime then just does not show its buttons */ }
			if ((first || testing) && ctx.hasUI) ctx.ui.notify(`It works: the AI answered and looked at Overtime. ${canDo(ctx.model)}`, "info");
		} else if (testing && ctx.hasUI) {
			ctx.ui.notify("The AI answered, but it did not use Overtime's actions. Pick another model with /model: this one may not use tools.", "warning");
		}
	});

	// Each answer: a failed one said in one sentence (a wrong key, no internet, no money left).
	pi.on("message_end", async (event: any, ctx) => {
		const m = event?.message;
		if (!m || m.role !== "assistant") return;
		const c = Number(m.usage?.cost?.total);
		if (Number.isFinite(c) && c > 0) talk.cost += c;
		talk.failed = m.stopReason === "error" ? inWords(m.errorMessage ?? "", ctx.model?.provider ?? m.provider) : "";
	});

	pi.on("tool_execution_end", async (event: any) => {
		if (String(event?.toolName ?? "").startsWith(BRIDGE) && !event.isError) talk.usedOvertime = true;
	});

	/** Pictures are about to go: true to send them, false to send the words only, null to send nothing. */
	const withPictures = async (ctx: ExtensionContext): Promise<boolean | null> => {
		const m: any = chosen(ctx);
		if (!m || m.input?.includes("image")) return true;
		const name = m.name ?? m.id;
		if (!ctx.hasUI) return false;
		const rank = (x: any) => (x.provider === m.provider ? 0 : 2) + (/flash/i.test(x.id) ? 0 : 1);
		const other: any = ((ctx as any).modelRegistry?.getAvailable?.() ?? [])
			.filter((x: any) => x.input?.includes("image")).sort((a: any, b: any) => rank(a) - rank(b))[0];
		const change = other && `Switch to ${other.name ?? other.id} (${other.provider}) and send`;
		const words = "Send the words only", no = "Do not send";
		const said = await ctx.ui.select(`${name} cannot see pictures.${other ? "" : " No model that can is set up here: /login or /model."}`,
			[...(change ? [change] : []), words, no]);
		if (said === words) return false;
		if (!change || said !== change) return null;
		if (await pi.setModel(other)) return true;
		ctx.ui.notify(`${other.name ?? other.id} could not be chosen. Pick another with /model.`, "warning");
		return null;
	};

	/** The pictures the player picks from one page's list. */
	const pick = async (ctx: ExtensionContext, list: OnPage[], most: number): Promise<OnPage[]> => {
		const chosenOnes: OnPage[] = [], done = "No more, go on";
		while (chosenOnes.length < most) {
			const left = list.filter((p) => !chosenOnes.includes(p));
			if (!left.length) break;
			const none = chosenOnes.length ? done : "None of these";
			const said = await ctx.ui.select(chosenOnes.length ? "Another picture from that page?" : "Pictures on that page. Which one?",
				[...(chosenOnes.length ? [none] : []), ...left.map((p) => p.label), ...(chosenOnes.length ? [] : [none])]);
			const hit = left.find((p) => p.label === said);
			if (!hit) break;
			chosenOnes.push(hit);
		}
		return chosenOnes;
	};

	// Pictures without a command: a dropped or pasted path, pi's file for a pasted picture, a link.
	pi.on("input", async (event: any, ctx) => {
		if (event.source === "extension" || !chosen(ctx)) return { action: "continue" };
		const typed: string = event.text ?? "";
		let found = findInText(typed);
		if (typed.length > MOST_TYPED) found = found.filter((f) => !f.url);
		found = found.filter((f) => !(f.url && prepared.includes(f.url)));
		if (!found.length && !event.images?.length) return { action: "continue" };

		const say = (text: string, kind: "info" | "warning" = "info") => { if (ctx.hasUI) ctx.ui.notify(text, kind); };
		const got: { name: string; bytes: Buffer; mimeType: string }[] = [];
		const used: { typed: string; names: string[] }[] = [];
		const add = (bytes: Buffer, mimeType: string, from: string): string => {
			let name = pictureName(from, mimeType);
			for (let i = 2; got.some((g) => g.name === name); i++) name = pictureName(`${pictureName(from, mimeType).replace(/\.\w+$/, "")}-${i}`, mimeType);
			got.push({ name, bytes, mimeType });
			return name;
		};
		let links = 0, failed = false;
		for (const f of found) {
			if (got.length >= MOST_ATTACHED) { say(`Only ${MOST_ATTACHED} pictures go with one message.`, "warning"); break; }
			try {
				if (f.path) {
					const p = readPicture(f.path);
					used.push({ typed: f.typed, names: [add(p.bytes, p.mimeType, f.path)] });
					continue;
				}
				if (++links > MOST_LINKS) continue;
				say(`Looking at ${f.url}`);
				const page = await fetchLink(f.url!);
				const kind = photoKind(page.bytes);
				if (kind) {
					used.push({ typed: f.typed, names: [add(page.bytes, kind, new URL(page.url).pathname)] });
				} else if (page.type.includes("html")) {
					const list = picturesOnPage(page.bytes.toString("utf8"), page.url);
					if (!list.length) throw new Error("No pictures were found on that page. Open it in your browser, save the picture, and drop it here.");
					if (!ctx.hasUI) continue;
					const names: string[] = [];
					for (const one of await pick(ctx, list, MOST_ATTACHED - got.length)) {
						try {
							const pic = await fetchLink(one.url), mime = photoKind(pic.bytes);
							if (!mime) throw new Error("That is not a PNG, JPG or WebP picture.");
							names.push(add(pic.bytes, mime, new URL(pic.url).pathname));
						} catch (e: any) { failed = true; say(`${one.label}: ${e.message}`, "warning"); }
					}
					if (names.length) used.push({ typed: f.typed, names });
					else failed = true;
				} else throw new Error("That link is not a PNG, JPG or WebP picture.");
			} catch (e: any) {
				failed = true;
				say(e.message, "warning");
			}
		}

		let rest = typed;
		for (const f of found) rest = rest.replace(f.typed, "");
		const back = () => { if (ctx.hasUI) ctx.ui.setEditorText?.(typed); return { action: "handled" as const }; };
		if (!got.length && !event.images?.length) return failed && !rest.trim() ? back() : { action: "continue" };

		const see = await withPictures(ctx);
		if (see === null) return back();
		for (const g of got) keep(g.name, g.bytes);
		const names = got.map((g) => `"${g.name}"`).join(", ");
		let text = typed;
		for (const u of used) text = text.replace(u.typed, () => u.names.map((n) => `"${n}"`).join(", "));
		if (got.length) {
			const note = `My photo${got.length > 1 ? "s are" : " is"} saved as ${names}.${see ? "" : " You cannot see it."}`;
			text = rest.trim() ? `${text}\n\n(${note})` : `${note} What can we make of ${got.length > 1 ? "them" : "it"} for the game?`;
			say(see ? `Attached: ${got.map((g) => g.name).join(", ")}. It goes to ${chosen(ctx)?.provider}, the AI you signed in with, and nobody else.`
				: `Saved as ${names}, but only your words are sent.`);
		}
		const images = [...(event.images ?? []), ...got.map((g) => ({ type: "image" as const, data: g.bytes.toString("base64"), mimeType: g.mimeType }))];
		return { action: "transform", text, images: see ? images : [] };
	});

	// Another model: say what it can do, and offer the switch back.
	pi.on("model_select", async (event: any, ctx) => {
		const id = event?.model?.id ?? "";
		if (id === talk.model) return;                    // the same one as before: nothing new to say
		talk.model = id;
		if (ctx.hasUI) ctx.ui.notify(`${event?.model?.name ?? id ?? "This AI"}: ${canDo(event?.model)}`, "info");
	});

	pi.registerToolRenderer((toolName, next) => {
		if (!toolName.startsWith(BRIDGE) && toolName !== GUIDE) return next();
		return { ...(next() ?? {}), renderCall: (args: any, theme: any) => new Text(theme.fg("toolTitle", statusWords(toolName, args)), 0, 0) };
	});

	for (const [name, c] of Object.entries(ASKS)) {
		pi.registerCommand(name, {
			description: c.about,
			handler: async (args, ctx) => { if (signedIn(ctx)) pi.sendUserMessage(c.ask((args ?? "").trim())); },
		});
	}

	pi.registerCommand("photo", {
		description: "Show the AI a photo of yours",
		handler: async (args, ctx) => {
			if (!signedIn(ctx)) return;
			try {
				const photo = takePhoto(args ?? "");
				const see = await withPictures(ctx);
				if (see === null) return;
				ctx.ui.notify(see ? `Copied as ${photo.name}. It goes to ${chosen(ctx)?.provider}, the AI you signed in with, and nobody else.`
					: `Copied as ${photo.name}, but only your words are sent.`, "info");
				const text = `My photo is saved as "${photo.name}".${see ? "" : " You cannot see it."} ${photo.words || "What do you see, and what can we make of it for the game?"}`;
				pi.sendUserMessage([{ type: "text", text }, ...(see ? [{ type: "image", data: photo.data, mimeType: photo.mimeType }] : [])] as any);
			} catch (e: any) {
				ctx.ui.notify(e.message, "warning");
			}
		},
	});

	pi.registerCommand("test", {
		description: "Ask the AI one short question, to see that it works",
		handler: async (_args, ctx) => {
			if (!signedIn(ctx)) return;
			talk.testing = true;
			pi.sendUserMessage("This is a test. Call app_status once, then say in one short sentence which game and roster you see.");
		},
	});

	pi.registerCommand("account", {
		description: "Which AI service, what it costs, change it or remove the key",
		handler: async (args, ctx) => {
			const m: any = chosen(ctx);
			if (!m) return ctx.ui.notify("No AI yet. Type /login to choose one and sign in.", "info");
			const service = String(m.provider ?? "");
			if ((args ?? "").trim() === "remove") {
				const ui: any = ctx.ui;
				const sure = typeof ui.confirm === "function"
					? await ui.confirm("Remove the key?", `The key of ${service} is removed from this terminal. You can type it again with /login.`)
					: true;
				if (!sure) return;
				let gone = false;
				try {
					gone = removeKey(service);
				} catch {
					return ctx.ui.notify("The key could not be removed. Close the terminal, then try again.", "warning");
				}
				// pi reads its key file again by itself; this makes its list of signed-in services follow. No internet.
				try { await (ctx as any).modelRegistry?.refresh?.({ allowNetwork: false }); } catch { /* the key is out of the file */ }
				return ctx.ui.notify(gone ? `The key of ${service} is removed from this terminal. Type /login to add one again.`
					: `No key of ${service} is kept in this terminal. If it is set in Windows as an environment variable, remove it there.`, "info");
			}
			ctx.ui.notify([
				`AI service: ${service}`,
				`Model: ${m.name ?? m.id}${m.name && m.id && m.name !== m.id ? ` (${m.id})` : ""}`,
				canDo(m),
				`This talk so far: ${soFar(ctx, m).cost}${soFar(ctx, m).tokens ? ` (${soFar(ctx, m).tokens} tokens)` : ""}`,
				"Change it: /model for another model, /login for another service.",
				`Remove the key of ${service}: /account remove`,
			].join("\n"), "info");
		},
	});

	pi.registerCommand("check", {
		description: "Show which tools I have",
		handler: async (_args, ctx) => {
			const tools = pi.getActiveTools();
			const other = tools.filter((t) => !t.startsWith(BRIDGE) && t !== GUIDE);
			const msg = other.length
				? `Warning: tools that are not Overtime's are on: ${other.join(", ")}`
				: `I have ${tools.length} tools, all Overtime's own: ${tools.map((t) => t.replace(BRIDGE, "")).join(", ")}.`;
			ctx.ui.notify(msg, other.length ? "warning" : "info");
		},
	});

	pi.registerCommand("help", {
		description: "What the TallCedar terminal can do",
		handler: async (_args, ctx) => {
			ctx.ui.notify(
				[
					"TallCedar terminal, for NHL 24",
					"  /tune [what]     tune how the game plays (a draft)",
					"  /texture [what]  start or check a texture design",
					"  /fix [what]      find out why something crashes",
					"  /photo <file>    show me a photo; it goes to the AI you signed in with, nobody else",
					"  /drafts          list your drafts",
					"Pictures: drop a file on the window, paste one with alt+v, or paste a link.",
					"  A link to a page lists its pictures and you pick.",
					`Keys: ${PARAGRAPH_KEY} deletes the paragraph the cursor is in (ctrl+z brings it back).`,
					"  /check           show which tools I have",
					"  /login           choose a model and sign in (kept in Overtime's folder)",
					"  /test            one short question, to see that it works",
					"  /account         your AI service, what this talk cost, change it or remove the key",
					"I can read Overtime, the game build and your drafts. I cannot open, change or delete your files.",
					"Built on pi, the open-source coding agent (pi.dev).",
				].join("\n"),
				"info",
			);
		},
	});
}
