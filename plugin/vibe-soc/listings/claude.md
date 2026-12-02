# Claude directory

**Vibe SoC** · `vibe-soc` · Plugin bundle

**上架文案**

Scaffold a SoC project, generate register and clock/reset design collateral, integrate RTL, and prepare verification and handoff evidence. Vibe SoC includes 15 skills with local stdio MCP servers. Running EDA requires a local toolchain and any applicable licenses.

This release excludes `upf-gen`, `io-top-gen`, and `noc-gen`.

## 发布者待办

1. 确认有资格提交的付费 Claude 套餐及组织角色。在将长期拥有 listing 的组织中登录开发者门户，并关联能向公开仓库写入的 GitHub 账号。[Claude directory 发布指南](https://claude.com/docs/directory/publish)
2. 选择 **Plugin bundle**，填写公开仓库 `siliconpeasant/vibe_soc` 和目录 `plugin/vibe-soc`。确保门户所读取的公开版本已包含该目录的 `.claude-plugin/plugin.json`、`README.md`、`LICENSE` 和 `skills/`。目录使用插件 README 作为描述。[提交清单](https://claude.com/docs/plugins/pre-submission-checklist) · [提交插件](https://claude.com/docs/plugins/submit)
3. 检查验证和安全扫描结果，提交人工审核，再由发布者操作发布。本机 stdio MCP 按插件安装指南接入，Claude directory 的 **MCP connector** 通道需要另行托管的远程 MCP 服务。[Claude directory 发布指南](https://claude.com/docs/directory/publish) · [Connector 提交要求](https://claude.com/docs/connectors/building/submission)
