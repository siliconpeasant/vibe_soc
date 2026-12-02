# ChatGPT Plugin Directory

**Vibe SoC** · `vibe-soc` · Developer Tools

**短描述**

SoC design workflows

**详情文案**

Vibe SoC bundles 12 skills for project setup, RTL integration, register and memory-map generation, clock/reset design, WaveDrom diagrams, verification, synthesis, and physical design handoff. Local MCP tools can scaffold a new project directly from the plugin. EDA execution requires a configured local toolchain and any applicable licenses. Vibe SoC (vibe-soc) is an open-source plugin in siliconpeasant/vibe_soc. The private GitHub repository siliconpeasant/agentic-soc is a separate project. This plugin does not use, include, or distribute its contents.

This release excludes `upf-gen`, `io-top-gen`, and `noc-gen`.

## 打包

在公开仓库的插件根目录创建 ZIP。归档包含本地 stdio 清单、技能、框架模板、许可证和图标。ZIP 输出到临时目录。

```bash
cd plugin/vibe-soc
bundle_dir=$(mktemp -d)
python3 - "$bundle_dir/vibe-soc.zip" <<'PY'
import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

with ZipFile(sys.argv[1], "x", compression=ZIP_DEFLATED) as bundle:
    files = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"]
    ).decode().split("\0")
    for name in sorted(set(files) - {""}):
        path = Path(name)
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Unexpected plugin path {path}")
        bundle.write(path)
PY
python3 -m zipfile -t "$bundle_dir/vibe-soc.zip"
printf '%s\n' "$bundle_dir/vibe-soc.zip"
```

`logo` 和 `composerIcon` 使用现有 512×512 PNG，清单也声明各自的深色版本。目录支持方形 PNG、JPEG、WebP 或 SVG，最小 48×48，栅格最大 4096×4096，每个文件最多 5 MiB。仓库校验要求图标在 48×48 至 4096×4096 之间且严格小于 5 MiB。[OpenAI 打包参考](https://developers.openai.com/plugins/build/plugins) · [提交与图标要求](https://developers.openai.com/plugins/deploy/submission)

## 发布者待办

当前 ZIP 声明本地 stdio MCP，应按桌面限定插件的提交规则核对资格。公开目录的本地 stdio 提交需要组织获得 OpenAI 允许。发布者还需核对图标使用权、支持和隐私信息及审核材料。[桌面限定提交规则](https://developers.openai.com/plugins/deploy/desktop-only)
