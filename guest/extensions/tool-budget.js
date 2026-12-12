// tool-budget.js — caps the total number of tool calls in a session.
// While under the budget this extension does nothing at all (no prompt
// changes, no tool changes); past it, every further tool call is rejected
// with an instruction to produce the final answer, so the session still
// ends with an ordinary assistant message.
// The limit comes from PI_TOOL_BUDGET; unset, zero or invalid disables it.
export default function (pi) {
    const limit = Number(process.env.PI_TOOL_BUDGET || 0);
    if (!Number.isFinite(limit) || limit <= 0) return;
    let used = 0;
    pi.on("tool_call", async (event) => {
        used++;
        if (used <= limit) return undefined;
        return {
            block: true,
            reason:
                "Tool call budget exhausted (" + limit + " calls used; this " +
                "call was rejected). Further tool calls will also be rejected. " +
                "Using only the information already gathered, give your final " +
                "answer to the user now.",
        };
    });
}
