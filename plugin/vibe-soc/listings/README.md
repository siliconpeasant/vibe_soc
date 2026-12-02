# 目录上架准备

展示名为 **Vibe SoC**，内部标识为 `vibe-soc`。这是公开仓库 `siliconpeasant/vibe_soc` 中的开源插件。GitHub 上已有的私有仓库 `siliconpeasant/agentic-soc` 是另一个项目，本插件不使用、不包含、不发布该私有仓库的任何代码或 issue。上架时请保留这段项目归属说明。

ChatGPT、Claude 和 Cursor 的目录素材对应同一套 12 项技能与本机 stdio MCP 服务。`soc_init` 可用插件本身创建项目和 agent 框架。EDA 执行需要本机工具链，配置方式见[安装指南](../README.md#创建项目和接入本机工具)。本版本未包含 `upf-gen`、`io-top-gen` 或 `noc-gen`。在目录审核前，发布者需确认 GitHub 用户 `siliconpeasant` 的公开像素头像（Cursor 常用的同一头像）及其衍生图标可用于该平台，现有文件和来源见[素材说明](../assets/SOURCE.md)。

| 平台 | 本地准备情况 |
| --- | --- |
| [ChatGPT Plugin Directory](chatgpt.md) | 便携清单、图标和 ZIP 打包命令 |
| [Claude directory](claude.md) | Claude plugin bundle 清单和仓库目录 |
| [Cursor Marketplace](cursor.md) | Cursor 插件清单和仓库目录 |
| [官方 MCP Registry](mcp-registry.md) | 发布前置条件与候选说明 |
| [Smithery](smithery.md) | 官方调整公告与当前状态 |

发布者本人负责确认公开仓库和图标使用授权、登录各门户、完成身份或权限验证、选择所需付费计划、提交审核及批准后发布。公开 HTTPS MCP 仅在将来另行提供服务器版本时需要，由维护者负责部署、域名验证、运营和审核材料。
