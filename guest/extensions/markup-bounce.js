// markup-bounce.js — some models write tool invocations out as plain text
// (their trained tool-call syntax) when no executable tool matches. Such
// text is never executed. When that happens, send one neutral notice asking
// for a direct answer, capped at PI_BOUNCE_MAX notices per session.
// The rule is condition-blind: it fires identically wherever markup appears.
export default function (pi) {
    const max = Number(process.env.PI_BOUNCE_MAX ?? 2);
    if (!Number.isFinite(max) || max <= 0) return;
    let bounces = 0;
    const MARK = "<|tool_call_start|>";
    pi.on("agent_before_settle", (event) => {
        if (bounces >= max) return;
        const msgs = (event.context && event.context.llmMessages) || [];
        for (let i = msgs.length - 1; i >= 0; i--) {
            const m = msgs[i];
            if (m.role !== "assistant") continue;
            const text = JSON.stringify(m.content || "");
            if (text.includes(MARK)) {
                bounces++;
                pi.sendUserMessage(
                    "Your previous message contained a tool invocation written out as text. " +
                        "It was not executed: a tool call written as text cannot run in this session. " +
                        "Do not write out tool invocations. Give your best direct answer to the " +
                        "original question now.",
                    { deliverAs: "followUp" }
                );
            }
            return; // only the most recent assistant message matters
        }
    });
}
