# Vibe SoC

Vibe SoC bundles 12 open-source skills for SoC development, from project setup and design collateral to RTL integration, verification, synthesis, and physical design handoff. Its local MCP tools include `soc_init`, which creates a new project with the agent framework and minimal chip/IP stubs. EDA runs on the machine hosting MCP and requires the applicable toolchain and licenses.

插件标识为 `vibe-soc`，原标识为 `agentic-soc`。这是公开仓库 `siliconpeasant/vibe_soc` 中的开源插件。私有 GitHub 仓库 `siliconpeasant/agentic-soc` 是独立项目，本插件不使用、不包含、不发布该仓库的内容。插件采用 [MIT 许可证](LICENSE)。图标来源见 [素材说明](assets/SOURCE.md)。

## 技能

| 领域 | 技能 |
| --- | --- |
| 项目、集成和交付 | `soc-build`, `soc-integrate`, `soc-openroad` |
| 寄存器、地址和存储器 | `yml2reg`, `xml2yml`, `excel-yml-gen`, `gen-asic-memmap`, `gen-memwrap` |
| 时钟复位和时序图 | `crg-design-gen`, `wavedrom-gen` |
| 可测性和库 | `dft-gen`, `lib-db-gen` |

`crg-design-gen` 将需求表转成设计 Excel 和 Draw.io / Excalidraw 时钟复位树。评审通过后，可在 `vibe_soc` 仓库内使用 `crg-gen` 从 Excel 生成 CRG RTL 和 SDC。`crg-gen`、`vibe-soc-loop` 和 `soc-pipeline` 是 `vibe_soc` 仓库专用技能，插件及其生成的项目均未包含。此版本未包含 `upf-gen`、`io-top-gen` 或 `noc-gen`。

插件另有 `get-started` 入门技能。

## 安装

使用公开仓库的本地目录，或获取独立的 `plugin/vibe-soc` 目录。独立插件目录已包含新项目所需的模板与框架，无需复制公开仓库中的 `chip/`、`ip/` 或 `pd/`。

### Codex CLI 和 ChatGPT Desktop

从含插件的公开仓库根目录注册本地目录。

```bash
codex plugin marketplace add .
codex plugin add vibe-soc@vibe-soc-local
```

在新会话的 `/plugins` 中确认 **Vibe SoC** 已启用。ChatGPT Desktop 可在本地 Codex 项目中从 **Plugins** 选择 `vibe-soc-local` 安装。[OpenAI 插件包装文档](https://developers.openai.com/plugins/build/plugins)

### Claude Code

单次会话可运行 `claude --plugin-dir ./plugin/vibe-soc`。持久安装可在仓库根目录启动 Claude Code 后执行以下命令，再运行 `/reload-plugins` 或重启客户端。[Claude Code 插件目录文档](https://code.claude.com/docs/en/plugins/create-marketplace)

```text
/plugin marketplace add .
/plugin install vibe-soc@vibe-soc-local
```

使用 `/vibe-soc:get-started` 打开入门技能。

### Cursor

将插件目录放到 Cursor 的本地插件目录。重启 Cursor 或运行 **Developer: Reload Window**，在 **Customize** 中确认 **Vibe SoC** 已加载。[Cursor 插件模板](https://github.com/cursor/plugin-template)

```bash
mkdir -p "$HOME/.cursor/plugins/local"
cursor_plugin_dir="$HOME/.cursor/plugins/local/vibe-soc"
test ! -e "$cursor_plugin_dir" && cp -R plugin/vibe-soc "$cursor_plugin_dir"
```

## 创建项目和接入本机工具

对客户端启用本地 stdio MCP 后，调用 `soc-build.soc_init`，例如 `project_name="demo_soc", output_dir="/path/to/projects"`。在插件会话中，请为 `output_dir` 指定绝对路径。如果客户端没有加载插件 MCP，可以从独立插件目录运行同一个初始化脚本。

```bash
python3 skills/soc-build/scripts/soc_project_init.py init demo_soc -o /path/to/projects
cd /path/to/projects/demo_soc
make agent-setup
```

新项目的 `.agents/` 包含技能、角色、规则、Loop 脚本及 MCP 配置源。`make agent-setup` 安装 Python 和 WaveDrom 依赖并生成客户端配置。Codex 读取项目的 `.codex/config.toml`，Claude Code 读取 `.mcp.json`。Cursor 可将所需条目从 `.mcp.json` 复制到项目的 `.cursor/mcp.json`，并用绝对路径指定项目里的启动器和服务脚本。打开新项目后启用项目服务，避免同时调用同一工具的插件实例和项目实例。

插件自身的 Python stdio 服务通过 `scripts/run_mcp_python.sh` 使用共享 Python 3.10+ 运行时，首次启动可安装依赖。直接使用插件内的 WaveDrom MCP 时，请用 Node.js 20+，在实际安装的插件目录运行 `npm ci --omit=dev --prefix skills/wavedrom-gen`。插件和生成项目都使用官方 WaveDrom 引擎与同一个 stdio 服务入口。

运行 lint、仿真、综合或物理设计前，需在运行 MCP 的机器上配置相应的 EDA 工具和许可证。云端会话无法直接启动用户机器上的本地 stdio 服务。

## 验证与发布资料

```bash
python3 -m pip install Pillow
python3 plugin/vibe-soc/scripts/check_plugin_assets.py
```

各平台的目录文案和打包说明见 [目录准备说明](listings/README.md)。
