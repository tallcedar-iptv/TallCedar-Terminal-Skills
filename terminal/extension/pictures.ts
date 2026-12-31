/**
 * Pictures in what the player types: a dropped or pasted file path, pi's own file for a pasted clipboard picture, a link
 * to a picture, or a link to a page whose pictures the player then picks from.
 *
 * Fetching is narrow on purpose: http and https only, no address of this PC or the home network, limits on size, count,
 * time and redirects, and the first bytes must be a picture. A site that refuses is told as it is; nothing is tried around it.
 */
import { lookup } from "node:dns";
import { existsSync, readFileSync, statSync } from "node:fs";
import http from "node:http";
import https from "node:https";
import { BlockList, isIP } from "node:net";
import { basename, extname } from "node:path";

export const MOST_PICTURE = 10 * 1024 * 1024;
export const MOST_PAGE = 3 * 1024 * 1024;
export const MOST_ATTACHED = 4;      // pictures with one message
export const MOST_LINKS = 4;         // links looked at in one message
export const MOST_LISTED = 30;       // pictures offered from one page
export const MOST_HOPS = 5;          // redirects
export const MOST_TYPED = 1500;      // a longer message is pasted material: its links are not opened

/** The kind of picture by its first bytes, not by its name. */
export function photoKind(b: Buffer): string {
	if (b.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))) return "image/png";
	if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return "image/jpeg";
	if (b.toString("latin1", 0, 4) === "RIFF" && b.toString("latin1", 8, 12) === "WEBP") return "image/webp";
	return "";
}

/** A file name Overtime's actions can use, with the ending that matches the bytes. */
export function pictureName(from: string, mimeType: string): string {
	const name = basename(from, extname(from)).replace(/[^A-Za-z0-9_-]+/g, "-").slice(0, 40).replace(/^-+|-+$/g, "") || "photo";
	return `${name}.${mimeType.split("/")[1].replace("jpeg", "jpg")}`;
}

// ---- what was typed ----

export type Found = { typed: string; path?: string; url?: string };

const LINK = /https?:\/\/[^\s<>"'`]+/gi;
const QUOTED = /"((?:[A-Za-z]:[\\/]|\/)[^"\r\n]*?\.(?:png|jpe?g|webp))"|'((?:[A-Za-z]:[\\/]|\/)[^'\r\n]*?\.(?:png|jpe?g|webp))'/gi;
// Unquoted, as a terminal or pi's paste writes it; the path may hold spaces (a user name).
const BARE = /(?<![A-Za-z0-9_:/\\])[A-Za-z]:[\\/][^\r\n"<>|*?:]*?\.(?:png|jpe?g|webp)(?![A-Za-z0-9_.\\/-])/gi;
const UNIX = /(?<![^\s])\/(?:\\ |[^\s"'<>|*?])+?\.(?:png|jpe?g|webp)(?![A-Za-z0-9_.\\/-])/gi;
// Links to files that are clearly no page and no picture: left in the words as they are.
const OTHER_FILE = /\.(?:zip|rar|7z|cimspkg|exe|msi|pdf|mp4|webm|mp3|txt|json|csv|gif|svg)(?:[?#]|$)/i;

/** The picture paths that exist and the links, in the order they were typed. */
export function findInText(text: string): Found[] {
	const hits: (Found & { at: number; end: number })[] = [];
	const free = (at: number, end: number) => !hits.some((h) => at < h.end && end > h.at);
	const add = (at: number, typed: string, more: Partial<Found>) => {
		if (free(at, at + typed.length)) hits.push({ at, end: at + typed.length, typed, ...more });
	};
	for (const m of text.matchAll(LINK)) {
		const url = m[0].replace(/[),.;:!?\]}]+$/, "");
		if (!OTHER_FILE.test(url)) add(m.index!, url, { url });
	}
	const isFile = (p: string) => { try { return existsSync(p) && statSync(p).isFile(); } catch { return false; } };
	for (const m of text.matchAll(QUOTED)) if (isFile(m[1] ?? m[2])) add(m.index!, m[0], { path: m[1] ?? m[2] });
	for (const re of [BARE, UNIX]) {
		for (const m of text.matchAll(re)) {
			const path = m[0].replace(/\\ /g, " ");
			if (isFile(path)) add(m.index!, m[0], { path });
		}
	}
	return hits.sort((a, b) => a.at - b.at).map(({ typed, path, url }) => ({ typed, path, url }));
}

/** A picture file from the PC. Throws one plain sentence. */
export function readPicture(path: string): { bytes: Buffer; mimeType: string; name: string } {
	if (statSync(path).size > MOST_PICTURE) throw new Error(`${basename(path)} is bigger than 10 MB. Save a smaller copy first.`);
	const bytes = readFileSync(path), mimeType = photoKind(bytes);
	if (!mimeType) throw new Error(`${basename(path)} is not a PNG, JPG or WebP picture.`);
	return { bytes, mimeType, name: pictureName(path, mimeType) };
}

// ---- addresses ----

const PRIVATE4 = new BlockList();
for (const [a, n] of [["0.0.0.0", 8], ["10.0.0.0", 8], ["100.64.0.0", 10], ["127.0.0.0", 8], ["169.254.0.0", 16], ["172.16.0.0", 12],
	["192.0.0.0", 24], ["192.0.2.0", 24], ["192.168.0.0", 16], ["198.18.0.0", 15], ["198.51.100.0", 24], ["203.0.113.0", 24],
	["224.0.0.0", 4], ["240.0.0.0", 4]] as [string, number][]) PRIVATE4.addSubnet(a, n, "ipv4");
const GLOBAL6 = new BlockList();
GLOBAL6.addSubnet("2000::", 3, "ipv6");
const SPECIAL6 = new BlockList();      // inside 2000::/3: tunnels that carry another address, and documentation
SPECIAL6.addSubnet("2001::", 32, "ipv6");
SPECIAL6.addSubnet("2001:db8::", 32, "ipv6");
SPECIAL6.addSubnet("2002::", 16, "ipv6");

/** True only for an address out on the internet. */
export function isPublic(address: string): boolean {
	const family = isIP(address);
	if (family === 4) return !PRIVATE4.check(address, "ipv4");
	if (family === 6) return GLOBAL6.check(address, "ipv6") && !SPECIAL6.check(address, "ipv6");
	return false;
}

/** What the tests change to reach their own local server. Nothing a player or a model types reaches this. */
export const net = { isPublic, ms: 15000 };

const MSG_LOCAL = "That link points to this PC or your home network, so it is not opened.";
const MSG_REFUSED = "The site refuses to let programs read it. Open it in your browser, save the picture, and drop it here.";

type Got = { bytes: Buffer; type: string; url: string };

/** One link fetched within the limits. Throws one plain sentence. */
export async function fetchLink(link: string, deadline = Date.now() + net.ms, hops = 0): Promise<Got> {
	let url: URL;
	try { url = new URL(link); } catch { throw new Error("That is not a link that can be opened."); }
	if (url.protocol !== "http:" && url.protocol !== "https:") throw new Error("Only http and https links are opened.");
	if (url.username || url.password) throw new Error("A link with a name or password in it is not opened.");
	const host = url.hostname.replace(/^\[|\]$/g, "");
	if (isIP(host) && !net.isPublic(host)) throw new Error(MSG_LOCAL);

	const left = deadline - Date.now();
	const slow = "The site took too long to answer.";
	if (left <= 0) throw new Error(slow);
	const next = await new Promise<Got | { to: string }>((done, fail) => {
		const req = (url.protocol === "https:" ? https : http).get(url, {
			agent: false,
			headers: { "user-agent": "TallCedar-Terminal", accept: "image/png,image/jpeg,image/webp,text/html;q=0.8" },
			// The address is checked where it is used, so a name cannot answer with another one in between.
			lookup: ((name: string, opts: any, cb: any) => {
				lookup(name, { all: true }, (err, list) => {
					if (err) return cb(err);
					if (!list.length || !list.every((a) => net.isPublic(a.address))) return cb(Object.assign(new Error(MSG_LOCAL), { code: "OT_LOCAL" }));
					if (opts?.all) cb(null, list);
					else cb(null, list[0].address, list[0].family);
				});
			}) as any,
		});
		const timer = setTimeout(() => stop(slow), left);
		const stop = (why: string) => { clearTimeout(timer); req.destroy(); fail(new Error(why)); };
		req.on("error", (e: any) => stop(e?.code === "OT_LOCAL" ? MSG_LOCAL : "The site could not be reached."));
		req.on("response", (res) => {
			const status = res.statusCode ?? 0, type = String(res.headers["content-type"] ?? "").toLowerCase();
			if (status >= 300 && status < 400 && res.headers.location) {
				clearTimeout(timer);
				req.destroy();
				try { return done({ to: new URL(res.headers.location, url).href }); } catch { return fail(new Error("The site sent a broken address.")); }
			}
			if ([401, 403, 429, 451].includes(status) || res.headers["cf-mitigated"]) return stop(MSG_REFUSED);
			if (status !== 200) return stop(`The site answered with an error (${status}).`);
			const most = type.startsWith("text/") || type.includes("html") ? MOST_PAGE : MOST_PICTURE;
			const big = most === MOST_PAGE ? "That page is too big to read." : "That picture is bigger than 10 MB.";
			if (Number(res.headers["content-length"]) > most) return stop(big);
			const parts: Buffer[] = [];
			let size = 0;
			res.on("data", (chunk: Buffer) => {
				size += chunk.length;
				if (size > most) return stop(big);
				parts.push(chunk);
			});
			res.on("error", () => stop("The download broke off."));
			res.on("aborted", () => stop("The download broke off."));
			res.on("end", () => { clearTimeout(timer); done({ bytes: Buffer.concat(parts), type, url: url.href }); });
		});
	});
	if ("to" in next) {
		if (hops >= MOST_HOPS) throw new Error("The site sent us round too many times.");
		return fetchLink(next.to, deadline, hops + 1);
	}
	return next;
}

// ---- pictures on a page ----

export type OnPage = { url: string; label: string };

function unescape(s: string): string {
	return s.replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&#x2F;|&#47;/gi, "/").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
}

/** Text from a page, safe to show on one line of a terminal. */
function clean(s: string): string {
	return unescape(s).replace(/[\p{Cc}\p{Cf}]+/gu, " ").replace(/\s+/g, " ").trim().slice(0, 60);
}

/** The pictures a page names: its preview picture, its images and its links to pictures. */
export function picturesOnPage(html: string, base: string): OnPage[] {
	const out: OnPage[] = [], seen = new Set<string>();
	const add = (src: string, label: string, must: boolean) => {
		let u: URL;
		try { u = new URL(unescape(src.trim()), base); } catch { return; }
		if (u.protocol !== "http:" && u.protocol !== "https:") return;
		if (/\.(?:svg|gif|ico)$/i.test(u.pathname) || (must && !/\.(?:png|jpe?g|webp)$/i.test(u.pathname))) return;
		if (seen.has(u.href) || out.length >= MOST_LISTED) return;
		seen.add(u.href);
		let file = u.pathname.split("/").pop() ?? "";
		try { file = decodeURIComponent(file); } catch { /* as it is */ }
		const about = clean(label);
		out.push({ url: u.href, label: `${out.length + 1}. ${about ? `${about} - ` : ""}${clean(file) || u.hostname}` });
	};
	const attrs = (tag: string) => {
		const a: Record<string, string> = {};
		for (const m of tag.matchAll(/([a-zA-Z_:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>"']+))/g)) a[m[1].toLowerCase()] = m[2] ?? m[3] ?? m[4] ?? "";
		return a;
	};
	const body = html.replace(/<!--[\s\S]*?-->|<(script|style)\b[\s\S]*?<\/\1>/gi, " ");
	for (const [tag] of body.matchAll(/<meta\b[^>]*>/gi)) {
		const a = attrs(tag);
		if (/^(?:og:image(?::url|:secure_url)?|twitter:image)$/.test(a.property ?? a.name ?? "") && a.content) add(a.content, "main picture", false);
	}
	for (const [tag] of body.matchAll(/<(?:img|a)\b[^>]*>/gi)) {
		const a = attrs(tag);
		if (/^<a/i.test(tag)) { if (a.href) add(a.href, a.title ?? "", true); continue; }
		if (Number(a.width) > 0 && Number(a.width) < 100) continue;      // icons and counters
		const sets = (a.srcset ?? a["data-srcset"] ?? "").split(/,\s+/).map((s) => s.trim().split(/\s+/)).filter((s) => s[0]);
		const largest = sets.sort((x, y) => (parseFloat(y[1]) || 0) - (parseFloat(x[1]) || 0))[0]?.[0];
		const src = largest ?? a["data-src"] ?? a.src;
		if (src) add(src, a.alt ?? "", false);
	}
	return out;
}
