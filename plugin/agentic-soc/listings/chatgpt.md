# ChatGPT Plugin Directory

**Agentic SoC** · `agentic-soc` · Developer Tools

**短描述**

SoC design workflows

**详情文案**

Plan an RTL change, identify the verification evidence it needs, and prepare a handoff. The skills work from design notes and reports you provide. Running EDA requires a separately configured local vibe_soc checkout and toolchain. The plugin ID is agentic-soc, an open-source plugin in siliconpeasant/vibe_soc. The private GitHub repository siliconpeasant/agentic-soc is a separate project. This plugin does not use, include, or distribute any of its code or issues.

## 打包

在插件根目录创建 skills-only ZIP。本命令仅选取清单、两项技能、许可证和声明的图标及来源。ZIP 输出到临时目录。

```bash
cd plugin/agentic-soc
bundle_dir=$(mktemp -d)
python3 - "$bundle_dir/agentic-soc.zip" <<'PY'
import sys
from zipfile import ZIP_DEFLATED, ZipFile

with ZipFile(sys.argv[1], "x", compression=ZIP_DEFLATED) as bundle:
    for path in (
        "plugin.json",
        "skills/get-started/SKILL.md",
        "skills/soc-workflow/SKILL.md",
        "LICENSE",
        "assets/SOURCE.md",
        "assets/logo.png",
        "assets/logo-dark.png",
        "assets/composer-icon.png",
        "assets/composer-icon-dark.png",
    ):
        bundle.write(path)
PY
python3 -m zipfile -t "$bundle_dir/agentic-soc.zip"
printf '%s\n' "$bundle_dir/agentic-soc.zip"
```

`logo` 和 `composerIcon` 使用现有 512×512 PNG，清单也声明各自的深色版本。目录支持方形 PNG、JPEG、WebP 或 SVG，最小 48×48，栅格最大 4096×4096，每个文件最多 5 MiB。仓库校验要求图标在 48×48 至 4096×4096 之间且严格小于 5 MiB。[OpenAI 打包参考](https://developers.openai.com/plugins/build/plugins) · [提交与图标要求](https://developers.openai.com/plugins/deploy/submission)

## 发布者待办

1. 登录 OpenAI Platform，选择有插件管理权限的组织和项目，完成个人或企业身份验证，确认图标使用权和审核所需的支持、隐私信息。[插件指南](https://developers.openai.com/plugins/plugin-guidelines)
2. 在 Plugins 提交门户选择已验证的开发者身份，上传 ZIP 并走 **Skills only**。检查元数据和技能扫描，确认账户及包满足当时的目录资格，再提交审核。获批后由发布者选择是否发布，客户端的安装权限取决于用户套餐和工作区设置。[提交指南](https://developers.openai.com/plugins/deploy/submission) · [ChatGPT 插件帮助](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
3. 如未来提交带服务器的独立版本，由维护者为适合公开托管的能力部署稳定、公开可达的 HTTPS MCP，验证域名并准备相应审核材料。服务器需随该版本的首次提交提供。公开目录的本地 stdio 例外要求 OpenAI 将发布组织加入获准伙伴名单。[提交指南](https://developers.openai.com/plugins/deploy/submission) · [桌面限定提交规则](https://developers.openai.com/plugins/deploy/desktop-only)
