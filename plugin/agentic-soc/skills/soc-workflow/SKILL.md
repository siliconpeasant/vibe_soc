---
name: soc-workflow
description: Turn SoC requirements, RTL diffs, and verification reports into a scoped work plan, evidence checklist, or handoff review.
---

# Plan or review a SoC change

1. **Scope.** State the module, intended behavior, acceptance criteria, and affected interfaces. Flag changes to registers, clocks, resets, timing constraints, or power domains for explicit review. Record assumptions that affect expected behavior.
2. **Plan.** Map each acceptance criterion to a file or interface and a focused check. Choose a stimulus, an expected result, and a failure condition. Cover reset and error recovery when they affect the change. If a local checkout is available, use the repository's Loop packet to select the stage and the registered tool.
3. **Review evidence.** Record the command or report, revision, and observed result for each executed check. Mark a check pending when evidence is absent or refers to a different revision. For synthesis or timing results, include the constraints and operating conditions relevant to the finding.
4. **Handoff.** Summarize the change, observed results, remaining checks, and decisions that require an owner. For a review, prioritize findings that can change implementation or acceptance.

For example, an RX framing-error recovery check can drive an invalid stop bit followed by a valid frame. The expected results are an error indication for the first frame, no accepted byte for that frame, and the correct byte for the second. Verify the precise timing against the design's stated framing and reset behavior.
