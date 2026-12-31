// Runs inside the terminal's own window: starts pi with exactly what Overtime wrote into start.json, and keeps the window
// open when it could not start, so the reason can be read.
import { readFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { createInterface } from "node:readline";

process.title = "TallCedar Terminal";
process.stdout.write("\x1b[8;42;110t");       // room for the name and the four things to try
process.stdout.write("\x1b[5 q");             // a thin bar for a cursor; pi shows the console's own one (PI_HARDWARE_CURSOR)
let why = "";
try {
	const { args, env, cwd } = JSON.parse(readFileSync(process.argv[2], "utf8"));
	const done = spawnSync(process.execPath, args, { stdio: "inherit", env: { ...process.env, PI_HARDWARE_CURSOR: "1", ...env }, cwd });
	process.stdout.write("\x1b[0 q");
	if (done.error) why = done.error.message;
	else if (done.status) why = `it stopped with code ${done.status}`;
} catch (e) {
	why = e.message;
}
if (why) {
	console.log(`\nThe TallCedar terminal stopped: ${why}`);
	createInterface({ input: process.stdin, output: process.stdout }).question("Press Enter to close. ", () => process.exit(1));
}
