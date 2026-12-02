---
name: get-started
description: Choose a Vibe SoC skill, scaffold a new project with soc_init, or find the local MCP and EDA setup needed for a task.
---

# Start with Vibe SoC

1. For a new project, call `soc-build.soc_init` with a project name and an absolute path to its parent directory. Run `make agent-setup` in the generated project and open it in your client to load its MCP configuration.
2. In a SoC workspace, read its `AGENTS.md` and use `vibe-soc-loop` to choose the workflow and required evidence.
3. For design generation, select the skill that matches the input and output. Use `crg-design-gen` for requirement tables and diagrams, then use `crg-gen` for RTL and SDC from the approved workbook.
4. For EDA, use the project's registered MCP tools on a machine with the required toolchain. When only material for planning or review is available, identify which validation remains pending.
