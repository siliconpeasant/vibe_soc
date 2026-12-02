---
name: get-started
description: Start an Agentic SoC session, decide whether the task needs local vibe_soc tools, and turn a design request into a review or implementation plan.
---

# Start with Agentic SoC

1. Identify the requested result, the module or IP it affects, and the available inputs. Typical inputs include a design requirement, an RTL diff, a register or clock/reset table, and a verification report.
2. For planning or review, use the supplied material with the `soc-workflow` skill. You can propose tests, review requirements, and identify missing evidence from text or files alone.
3. For local implementation or EDA, confirm that the public `vibe_soc` checkout is the active workspace. Read its `AGENTS.md` and follow its current Loop routing. Use the registered repository MCP tools for EDA.
4. If local tools are unavailable, continue with the parts that can be done from the available material. Mark any proposed validation as pending. When the user asks to configure tools, point them to `plugin/agentic-soc/README.md` in the public `siliconpeasant/vibe_soc` repository.

Try asking “Turn this UART change into a test plan. RX must recover after a framing error without dropping the next valid frame. List the required evidence.”
