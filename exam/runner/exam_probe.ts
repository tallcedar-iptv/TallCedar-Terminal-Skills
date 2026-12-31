// Exam only: loaded after the TallCedar terminal's own extension, the way Overtime's tests load their probe
// (tests/terminal_probe.ts in Overtime). Adds no tool and no command. It tells the exam runner, through notify, which
// tools pi ran and the answer when the model is done. Not tried with pi yet.
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

function lastText(messages: any[]): { text: string; usage: any } {
	for (let i = messages.length - 1; i >= 0; i--) {
		const m = messages[i];
		if (m?.role !== "assistant") continue;
		const parts = Array.isArray(m.content) ? m.content : [{ type: "text", text: String(m.content ?? "") }];
		return { text: parts.filter((p: any) => p?.type === "text").map((p: any) => p.text).join("\n"), usage: m.usage ?? {} };
	}
	return { text: "", usage: {} };
}

export default function (pi: ExtensionAPI) {
	pi.on("tool_execution_start", async (event: any, ctx: any) => {
		ctx.ui?.notify("EXAM-TOOL " + JSON.stringify({ name: event.toolName, args: event.args }), "info");
	});
	pi.on("agent_end", async (event: any, ctx: any) => {
		const end = lastText(Array.isArray(event?.messages) ? event.messages : []);
		ctx.ui?.notify("EXAM-END " + JSON.stringify(end), "info");
	});
}
