# Cursor Marketplace

**Vibe SoC** · `vibe-soc`

**上架文案**

Create a SoC project, generate design collateral, wire up RTL modules, and review verification evidence in Cursor. Vibe SoC provides 15 skills and local MCP servers. EDA execution requires a configured local toolchain.

This release excludes `upf-gen`, `io-top-gen`, and `noc-gen`.

## 发布者待办

1. 在干净的 Cursor 本地安装中确认技能、本机 MCP 和图标可见。插件清单位于 `plugin/vibe-soc/.cursor-plugin/plugin.json`，仓库根的 `.cursor-plugin/marketplace.json` 指向该目录。[Cursor 插件文档](https://cursor.com/docs/plugins) · [官方插件模板](https://github.com/cursor/plugin-template)
2. 确保目录和清单已出现在公开 Git 仓库 `siliconpeasant/vibe_soc`，登录 Cursor 提交门户，提交仓库链接及要求的资料，等待人工审核。后续根据门户审核结果完成发布步骤。[Cursor Marketplace 发布入口](https://cursor.com/marketplace/publish) · [官方审核准备说明](https://github.com/cursor/plugins/blob/main/create-plugin/skills/review-plugin-submission/SKILL.md)
