# SoC Project Agent Guide

`.agents/` is canonical for skills, roles, rules, MCP configuration, and Loop
scripts. Run `make agent-setup` after checkout or agent configuration changes
to install the runtime and generate client adapters.

Route SoC tasks with `python3 .agents/scripts/loop_context.py . --format text`.
The packet is the routing source of truth. Use `dev` for one workspace and
owner, `merge` for delivery, and `signoff` when the packet identifies high risk.
Read the returned rules before making changes.

Keep chip modules under `chip/`, reusable IP under `ip/`, shared tools under
`scripts/`, and OpenROAD handoff under `pd/openroad/`. Use module-local design
and verification directories. Keep logs, waveforms, and tool configurations
out of Git.

For material RTL work, follow `doc → rtl → {verif, syn} → formal → handoff`.
Run EDA through registered MCP tools. In `dev`, run targeted `soc_sim` when
a meaningful test exists, otherwise run `soc_comp`. For a single iteration,
do not run both by default. Use current artifacts and tool evidence when
reporting results.

Keep task worktrees under the ignored `tmp/worktrees/` directory using
`scripts/prepare_task_worktree.sh` when working in Git. Get approval before
publishing work or changing reviewed interfaces, clock/reset behavior, address
maps, or waivers.
