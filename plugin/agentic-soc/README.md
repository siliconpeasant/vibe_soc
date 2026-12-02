# Agentic SoC

Agentic SoC is an open-source skills bundle for SoC design and verification. Use it to turn RTL requirements into an implementation plan, map acceptance criteria to tests, and identify missing evidence in a handoff. The skills can work from the design notes and reports you supply. Running EDA requires a separately configured local vibe_soc checkout and toolchain.

内部标识为 `agentic-soc`，这是公开仓库 `siliconpeasant/vibe_soc` 中的开源插件。GitHub 上已有的私有仓库 `siliconpeasant/agentic-soc` 是另一个项目，本插件不使用、不包含、不发布该私有仓库的任何代码或 issue。插件文本、清单和脚本采用 [MIT 许可证](LICENSE)。图标来源见 [素材说明](assets/SOURCE.md)。

## 安装技能

从公开仓库获取包含 `plugin/agentic-soc/` 的版本，并在仓库根目录执行下面对应客户端的命令。

```bash
git clone https://github.com/siliconpeasant/vibe_soc.git
cd vibe_soc
```

### Codex CLI

```bash
codex plugin marketplace add .
codex plugin add agentic-soc@vibe-soc-local
```

启动新的 Codex 会话，在 `/plugins` 中找到 Agentic SoC。若客户端提供本地目录但没有 `codex plugin add` 子命令，可从 ChatGPT Desktop 的本地目录安装。[OpenAI 插件包装文档](https://developers.openai.com/plugins/build/plugins)

### Claude Code

单次会话可运行 `claude --plugin-dir ./plugin/agentic-soc`。持久安装时，在 Claude Code 会话中执行以下命令，再运行 `/reload-plugins` 或重启客户端。[Claude Code 插件目录文档](https://code.claude.com/docs/en/plugins/create-marketplace)

```text
/plugin marketplace add .
/plugin install agentic-soc@vibe-soc-local
```

用 `/agentic-soc:get-started` 打开入门技能。

### Cursor

把插件目录复制到本地插件目录。下面的命令会在已有同名安装时跳过复制。重启 Cursor 或运行 **Developer: Reload Window**，在 **Customize** 中确认 Agentic SoC 的两项技能已加载。受组织策略管理的客户端需要允许导入本地插件。[Cursor 插件模板](https://github.com/cursor/plugin-template) · [本地插件开发说明](https://github.com/cursor/plugins/blob/main/create-plugin/skills/create-plugin-scaffold/SKILL.md)

```bash
mkdir -p "$HOME/.cursor/plugins/local"
cursor_plugin_dir="$HOME/.cursor/plugins/local/agentic-soc"
test ! -e "$cursor_plugin_dir" && cp -R plugin/agentic-soc "$cursor_plugin_dir"
```

### ChatGPT Desktop

在桌面应用的 **Codex** 中打开本机仓库项目。从 **Plugins** 选择仓库提供的本地目录 `vibe-soc-local`，安装 **Agentic SoC**。应用尚未显示目录时，重启应用，或先在同一台机器、同一 Codex 配置下执行 `codex plugin marketplace add .`。工作区策略可能限制本地目录。[OpenAI 本地插件目录说明](https://developers.openai.com/plugins/build/plugins) · [ChatGPT 插件帮助](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

安装后可试用这条提示：“用 Agentic SoC 给 UART 接收端拟测试计划。出现帧错误后，下一帧有效数据必须正常接收。请列出预期结果和验收证据。”

## 接入本机 EDA

执行 EDA 前，请 clone 上面的公开仓库，并在实际运行 MCP 的机器上从仓库根目录执行 `make agent-setup`。该命令装配仓库的 agent 配置和 MCP 运行时。Verilator、VCS、SpyGlass、OpenROAD 等仍需按任务在该机器上准备相应工具链，并在使用商业工具时配置有效许可证和所需网络访问。技能包本身无需这一步即可做方案规划和报告评审。

| 客户端 | 接入方式 |
| --- | --- |
| Codex CLI | 从仓库根启动 Codex，信任项目以加载生成的 `.codex/config.toml`。使用 `/mcp` 确认所需服务已启用。 |
| Claude Code | 从仓库根启动会话，按提示批准需要使用的项目 `.mcp.json` 条目。使用 `/mcp` 检查连接。 |
| Cursor | 打开本机仓库，从生成的 `.mcp.json` 选取所需的 stdio 条目并合并到项目级 `.cursor/mcp.json` 的 `mcpServers`。使用下面的启动方式固定仓库工作目录，在 MCP 设置中确认连接。 |
| ChatGPT Desktop | 在本地 Codex 项目中复用生成的 `.codex/config.toml`。也可在 **Settings → MCP servers → Add server** 中选择 STDIO，填写下面的 command 和 args 后重启，避免重复添加同一个服务。 |

下面以生成配置中的 `soc-build` 为例。把 `/path/to/vibe_soc` 替换成本机仓库绝对路径。Cursor 使用完整条目，ChatGPT Desktop 设置页填写同一条目中的 `command` 与各个 `args`。

```json
{
  "mcpServers": {
    "soc-build": {
      "command": "/bin/sh",
      "args": [
        "-c",
        "cd \"$1\" && shift && exec \"$@\"",
        "soc-build",
        "/path/to/vibe_soc",
        "/bin/sh",
        "scripts/mcp_python.sh",
        ".agents/skills/soc-build/mcp_server.py"
      ]
    }
  }
}
```

连接后先确认客户端能列出工具，再按仓库的 Loop 流程调用。将许可证和本机环境配置留在运行 MCP 的机器上。公开包只包含技能和展示素材，云端会话无法通过该包启动你机器上的 stdio 进程。[Codex 和 ChatGPT Desktop 的 MCP 配置](https://developers.openai.com/codex/mcp) · [Claude Code 的 MCP 配置](https://code.claude.com/docs/en/mcp) · [Cursor 的 MCP 配置示例](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-cursor.md)

## 验证和发布准备

图标检查使用 Python 3.10+。栅格图像校验需要 Pillow，可在 Python 虚拟环境中安装。

```bash
python3 -m pip install Pillow
python3 plugin/agentic-soc/scripts/check_plugin_assets.py
```

各平台的上架文案、账户要求和待办事项见 [目录准备说明](listings/README.md)。
