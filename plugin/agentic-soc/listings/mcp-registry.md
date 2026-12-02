# 官方 MCP Registry

**候选文案，仅供未来独立服务器版本完善**

Agentic SoC for vibe_soc. A future server package would expose a defined subset of SoC workflow tools. Its supported tools, setup, and runtime requirements will be documented with that package.

官方 Registry 登记的是 MCP 服务器。当前交付提供 skills-only 插件，仓库另有通过 `make agent-setup` 配置的本机 stdio MCP。Registry 上架还缺一个可独立安装、带版本的服务器分发包，以及与分发包对应的 `server.json`。[官方 MCP Registry 快速入门](https://modelcontextprotocol.io/registry/quickstart)

## 发布者待办

1. 选定独立可分发的能力，明确依赖和运行前置条件。为 stdio 服务建立 npm 或 PyPI 等分发包，并在相应平台发布版本。按 Registry 规则配置包的身份声明和命名空间。
2. 根据实际发行信息填写 `server.json`，声明真实的包标识、版本和 stdio transport。未来确有公开部署的 HTTPS MCP 时，再为该服务器填写 `remotes`。
3. 由维护者使用有命名空间权限的 GitHub 身份执行 `mcp-publisher login github`，核对元数据后执行 `mcp-publisher publish`。登记服务器元数据不会替用户安装 EDA 工具链。[身份验证和发布步骤](https://modelcontextprotocol.io/registry/quickstart)
