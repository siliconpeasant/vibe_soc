# Packaging notes

- The plugin bundles 12 SoC skills plus the optional `get-started` skill.
  `crg-gen`, `vibe-soc-loop`, and `soc-pipeline` stay in the `vibe_soc`
  repository and are outside both the plugin and the project scaffold.
  Keep the two copies of `soc-build` in sync.
- `crg-design-gen` comes from the public `soc_agent_skill` revision that
  introduced the combined frontend CRG design workflow (`7b9eb25`).
- `wavedrom-gen` retains the standalone plugin's server, lockfile, examples
  and references (`98bcb57`). The portable and client-specific MCP files use
  the same server with each client's plugin-root variable.
- `soc-integrate` uses the expanded vibe_soc implementation and includes the
  standalone skill's examples and client metadata.
- `project/` supplies the files installed at the generated project root.
  The plugin's `agents/`, `rules/`, `scripts/` and selected `skills/` supply
  `.agents/` in that project. `mcp-servers.json` is the project-side source for
  `make agent-setup`.
