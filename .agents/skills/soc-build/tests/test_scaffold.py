from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "soc_project_init.py"
SPEC = importlib.util.spec_from_file_location("soc_project_init", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

EXCLUDED_SKILLS = ("crg-gen", "vibe-soc-loop", "soc-pipeline")


class ScaffoldTest(unittest.TestCase):
    def test_installed_framework_can_scaffold_another_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(MODULE.init_project("first_soc", tmp), 0)
            first = Path(tmp) / "first_soc"
            self.assert_agent_framework(first)
            legacy_skill = first / ".agents/skills/crg-gen"
            legacy_skill.mkdir()
            (legacy_skill / "SKILL.md").write_text("# Legacy CRG skill\n", encoding="utf-8")
            manifest_path = first / ".agents/mcp-servers.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["servers"].append({
                "name": "crg-gen",
                "script": ".agents/skills/crg-gen/mcp_server.py",
            })
            manifest_path.write_text(json.dumps(manifest))

            installed = first / ".agents/skills/soc-build/scripts/soc_project_init.py"
            spec = importlib.util.spec_from_file_location("installed_soc_project_init", installed)
            installed_module = importlib.util.module_from_spec(spec)
            assert spec.loader is not None
            spec.loader.exec_module(installed_module)
            self.assertEqual(installed_module.init_project("second_soc", tmp), 0)

            self.assert_agent_framework(Path(tmp) / "second_soc")

    def assert_agent_framework(self, root: Path) -> None:
        agents = root / ".agents"
        skills = {path.parent.name for path in (agents / "skills").glob("*/SKILL.md")}
        self.assertEqual(skills, set(MODULE.FRAMEWORK_SKILLS))
        self.assertTrue((root / "AGENTS.md").is_file())
        self.assertTrue((root / "scripts/sync_mcp_runtime.py").is_file())
        makefile = (root / "Makefile").read_text()
        self.assertIn("agent-setup:", makefile)
        manifest = json.loads((agents / "mcp-servers.json").read_text())
        server_names = {server["name"] for server in manifest["servers"]}
        self.assertIn("crg-design-gen", server_names)
        for skill in EXCLUDED_SKILLS:
            self.assertFalse((agents / "skills" / skill).exists())
            self.assertNotIn(skill, server_names)
            self.assertNotIn(skill, makefile)
        for server in manifest["servers"]:
            if "script" in server:
                self.assertTrue((root / server["script"]).is_file(), server)

    def test_canonical_project_contract(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(MODULE.init_project("demo_soc", tmp, "demo_top"), 0)
            root = Path(tmp) / "demo_soc"
            self.assertTrue((root / "chip/top/de/rtl/demo_top.v").is_file())
            self.assertFalse((root / "chip/top/de/rtl/top.v").exists())
            for directory in (
                "docs",
                "de/rtl",
                "de/lint",
                "de/cdc",
                "de/syn",
                "de/formal",
                "de/run",
                "dv/tb",
                "dv/verif",
                "dv/tests",
                "dv/sim",
                "dv/cov",
            ):
                self.assertTrue((root / "chip/top" / directory).is_dir(), directory)
            self.assertEqual(
                (root / "chip/top/de/rtl/filelist.f").read_text(),
                "$SOC/chip/top/de/rtl/demo_top.v\n",
            )
            self.assertTrue((root / "ip/digital/template_ip/de/rtl/filelist.f").is_file())
            self.assertTrue((root / "ip/digital/template_ip/docs").is_dir())
            self.assertTrue((root / "scripts/paths.mk").is_file())
            self.assertTrue((root / "scripts/config.mk").is_file())
            self.assertTrue((root / "scripts/local.mk.example").is_file())
            self.assertTrue((root / "scripts/validate_filelist.py").is_file())
            self.assertTrue((root / "scripts/build_fingerprint.py").is_file())
            self.assertTrue((root / "scripts/run_regression.py").is_file())
            self.assertTrue((root / "scripts/toolchains/vcs.mk").is_file())
            self.assertTrue((root / "scripts/syn/dc_synth.tcl").is_file())
            self.assertTrue((root / "scripts/formal/formality_verify.tcl").is_file())
            self.assertTrue((root / "scripts/clp/clp_rtl_upf_check.tcl").is_file())
            self.assertFalse((root / "scripts/local.mk").exists())
            readme = (root / "README.md").read_text()
            self.assertIn("de/       # rtl/lint/cdc/syn/formal/run", readme)
            self.assertNotIn("template_ip/  # IP 模板示例 (可独立编译仿真)\n│           ├── rtl/", readme)
            project_contract = (root / "CLAUDE.md").read_text()
            self.assertIn("`doc -> rtl -> {verif, syn}`", project_contract)
            self.assertNotIn("`rtl/` + `constraints/`", project_contract)
            self.assertIn("include $(PROJECT_ROOT)/scripts/config.mk", (root / "Makefile").read_text())
            common = (root / "scripts/common.mk").read_text()
            self.assertIn("include $(PROJECT_ROOT)/scripts/paths.mk", common)
            self.assertIn("include $(PROJECT_ROOT)/scripts/config.mk", common)
            self.assertIn("comp: $(FILELIST)", common)
            self.assertIn("sim:\n", common)
            self.assertIn("formal-upf: formal", common)
            self.assertIn("clp-upf:\n", common)
            config = (root / "scripts/config.mk").read_text()
            self.assertIn(".SHELLFLAGS := -o pipefail -c", config)
            module_make = (root / "chip/top/Makefile").read_text()
            self.assertIn("MODULE_NAME   = demo_top", module_make)
            self.assertIn("RTL_TOP       = demo_top", module_make)
            self.assertIn("include $(PROJECT_ROOT)/scripts/common.mk", module_make)
            self.assertNotIn("lint.log || true", module_make)

    def test_add_chip_creates_rtl_and_filelist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            MODULE.init_project("demo_soc", tmp, "demo_top")
            root = Path(tmp) / "demo_soc"
            self.assertEqual(MODULE.add_chip_module("dma", root), 0)
            self.assertTrue((root / "chip/dma/de/rtl/dma.v").is_file())
            self.assertTrue((root / "chip/dma/de/lint").is_dir())
            self.assertTrue((root / "chip/dma/de/cdc").is_dir())
            self.assertTrue((root / "chip/dma/de/formal").is_dir())
            self.assertTrue((root / "chip/dma/docs").is_dir())
            self.assertEqual(
                (root / "chip/dma/de/rtl/filelist.f").read_text(),
                "$SOC/chip/dma/de/rtl/dma.v\n",
            )
            self.assertEqual(
                (root / "chip/dma/Makefile").read_text(),
                "# dma module\n"
                "PROJECT_ROOT ?= $(shell cd ../.. && pwd -P)\n"
                "MODULE_NAME   = dma\n"
                "include $(PROJECT_ROOT)/scripts/common.mk\n",
            )


if __name__ == "__main__":
    unittest.main()
