# 实施记录

## 本地改动

- 在 `plugin/agentic-soc/` 增加 Agent Plugins 1.0 清单、Claude Code 和 Cursor 清单，以及 `get-started` 和 `soc-workflow` 技能。首版版本号为 `0.1.0`。插件的文本、清单和脚本使用 MIT，原有头像与图标沿用素材来源说明。
- 仓库根 README 增加了安装入口。Codex、ChatGPT Desktop 和 Claude Code 共用仓库根的 `.claude-plugin/marketplace.json`，Cursor 使用自己的目录清单。公开包只交付技能和素材。本机 EDA 接入复用仓库在 `make agent-setup` 后生成的 MCP 配置。
- `listings/` 提供 ChatGPT、Claude、Cursor 的上架文案及发布待办，同时记录官方 MCP Registry 的缺项和 Smithery 的调整。Registry 需先有独立可安装的服务器发行版，届时再填写 `server.json`。Cursor 文档入口核对时跳转至更新后的文档站，说明另附 Cursor 官方源码模板和发布门户。

## 已验证

- Codex CLI 0.172.0 使用隔离配置从当前工作树发现并安装插件。Codex app-server 识别到展示名、图标、两项技能及入门技能，并报告零个随包 MCP 服务。
- `python3 plugin/agentic-soc/scripts/check_plugin_assets.py` 通过。所有清单引用的图标均为 512×512，均低于 5 MiB。用临时样例覆盖了尺寸边界、非方形、格式错误、缺失文件、越界路径、容量边界和非法 JSON。素材目录七个文件的 SHA-256 与实施前一致。
- 执行了 ChatGPT ZIP 打包示例并核对归档内容和路径。用模拟启动器确认 README 的 stdio 示例可从包含空格的仓库路径进入正确工作目录。
- `git diff --check` 和 `python3 scripts/check_repo_hygiene.py --root .` 通过。当前环境缺少 `make`，后者是 `make check-repo` 调用的检查脚本。

## 待实测和发布

- 在装有 Claude Code、Cursor 和 ChatGPT Desktop 的环境按安装指南做一次干净安装，确认两项技能可见。需要跑 EDA 时，在工具链所在机器运行 `make agent-setup`，检查 MCP 连接并按仓库 Loop 选择验证任务。本次未运行 EDA，也未连接本机 MCP 执行任务。
- 维护者发布前需确认图标使用权、平台账户和付费计划、组织权限以及支持和隐私信息。各平台还需由发布者本人登录、验证、提交审核和发布。未来如有独立远程服务器版本，需先部署真实公开 HTTPS MCP，并满足对应平台的审核条件。
- 改动保留在指定工作树。未执行 Git commit、push、合并、市场提交、Registry 登录或发布，也未部署公开 MCP。
