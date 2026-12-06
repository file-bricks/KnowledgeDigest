"""
Contract and metadata tests for KnowledgeDigest (Pfad A).
Validates PEP 621 compliance, version parity, manifest consistency,
workflow constraints, and banner guardrails.
"""

import json
import py_compile
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_pyproject() -> dict:
    pyproject_path = REPO_ROOT / "pyproject.toml"
    assert pyproject_path.is_file(), "pyproject.toml must exist"
    try:
        import tomllib
        with open(pyproject_path, "rb") as f:
            return tomllib.load(f)
    except ImportError:
        try:
            import tomli as tomllib
            with open(pyproject_path, "rb") as f:
                return tomllib.load(f)
        except ImportError:
            # Minimal fallback parser for core fields
            content = pyproject_path.read_text(encoding="utf-8")
            data = {"project": {}, "project.urls": {}}
            for line in content.splitlines():
                line = line.strip()
                if line.startswith("name ="):
                    data["project"]["name"] = line.split("=", 1)[1].strip().strip('"')
                elif line.startswith("version ="):
                    data["project"]["version"] = line.split("=", 1)[1].strip().strip('"')
            return data


def test_pyproject_pep621_structure():
    """Verify PEP 621 compliant pyproject.toml fields."""
    config = _load_pyproject()
    project = config.get("project", {})

    assert project.get("name") == "knowledgedigest"
    assert project.get("version") == "0.4.0"
    assert project.get("requires-python") == ">=3.10"
    assert project.get("readme") == "README.md"

    # License check
    license_field = project.get("license")
    assert license_field == {"text": "MIT"} or license_field == "MIT"

    # URLs check
    urls = project.get("urls", {})
    assert "Homepage" in urls
    assert "Repository" in urls
    assert "Issues" in urls
    assert "Documentation" in urls
    assert "Architecture" in urls
    assert "Changelog" in urls
    assert "Security" in urls
    assert "Parent Organization" in urls
    assert "Umbrella Ecosystem" in urls


def test_version_parity():
    """Ensure version parity between package __init__.py and pyproject.toml."""
    config = _load_pyproject()
    pyproject_version = config.get("project", {}).get("version")

    init_file = REPO_ROOT / "__init__.py"
    assert init_file.is_file(), "__init__.py must exist"
    init_content = init_file.read_text(encoding="utf-8")
    match = re.search(r'__version__\s*=\s*["\']([^"\']+)["\']', init_content)
    assert match, "__version__ not found in __init__.py"
    assert match.group(1) == pyproject_version, f"Version mismatch: {match.group(1)} != {pyproject_version}"


def test_ellmos_module_v2_manifest():
    """Ensure ellmos-module.v2.json exists and is aligned."""
    manifest_path = REPO_ROOT / "ellmos-module.v2.json"
    assert manifest_path.is_file(), "ellmos-module.v2.json must exist"

    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert data.get("schema") == "ellmos.module.v2"
    assert data.get("id") == "KnowledgeDigest"

    repo_url = data.get("source_of_truth", {}).get("repository")
    assert repo_url == "https://github.com/file-bricks/knowledgedigest"


def test_all_python_files_compile():
    """Verify that all tracked Python files compile to valid bytecode without syntax errors."""
    python_files = list(REPO_ROOT.glob("*.py")) + list(REPO_ROOT.glob("gui/**/*.py")) + list(REPO_ROOT.glob("tests/**/*.py"))
    assert len(python_files) >= 15, "Expected at least 15 Python files in repository"

    for py_file in python_files:
        # Ignore temporary or cache files if any
        if any(part.startswith(".") or part in ("venv", ".venv", "build", "dist") for part in py_file.parts):
            continue
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            raise AssertionError(f"Bytecode compilation failed for {py_file}: {exc}") from exc


def test_ci_workflow_integrity():
    """Ensure .github/workflows/tests.yml specifies required guardrails."""
    workflow_file = REPO_ROOT / ".github" / "workflows" / "tests.yml"
    assert workflow_file.is_file(), "tests.yml workflow must exist"
    content = workflow_file.read_text(encoding="utf-8")

    assert "timeout-minutes: 15" in content
    assert "cancel-in-progress: true" in content
    assert "actions/checkout@v4" in content
    assert "actions/setup-python@v5" in content
    assert "actions/checkout@v6" not in content
    assert "actions/setup-python@v6" not in content
    assert "3.13" in content


def test_banner_and_asset_guardrail():
    """Verify banner assets exist and are referenced without duplication (HOOK-BANNER-ASSET-01)."""
    banner_png = REPO_ROOT / "assets" / "banner.png"
    banner_svg = REPO_ROOT / "assets" / "banner.svg"

    assert banner_png.is_file(), "assets/banner.png must exist"
    assert banner_svg.is_file(), "assets/banner.svg must exist"
    assert banner_png.stat().st_size > 0, "assets/banner.png must not be empty"
    assert banner_svg.stat().st_size > 0, "assets/banner.svg must not be empty"

    readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    banner_matches = re.findall(r'(?:<img[^>]+banner|\!\[[^\]]*banner[^\]]*\])', readme_text, re.IGNORECASE)
    assert len(banner_matches) == 1, f"Expected exactly 1 banner in README.md, found {len(banner_matches)}"


def test_canonical_notice_attribution():
    """Verify canonical NOTICE file exists and attributes Lukas Geiger, file-bricks, and open-bricks."""
    notice_file = REPO_ROOT / "NOTICE"
    assert notice_file.is_file(), "NOTICE file must exist in repo root"
    content = notice_file.read_text(encoding="utf-8")
    assert "KnowledgeDigest" in content
    assert "Lukas Geiger" in content
    assert "file-bricks" in content
    assert "open-bricks" in content
    assert "MIT License" in content


def test_pyproject_version_freeze_and_license_files():
    """Verify PEP 621 version is strictly frozen at 0.4.0 (T-20260920-167562623) and no internal logs/basetemp."""
    pyproject_file = REPO_ROOT / "pyproject.toml"
    content = pyproject_file.read_text(encoding="utf-8")
    assert 'version = "0.4.0"' in content, "Path B runs must NEVER bump version (T-20260920-167562623)"
    assert 'license-files = ["LICENSE", "NOTICE", "THIRD_PARTY_LICENSES.md"]' in content
    assert "Notice" in content
    assert "Third-Party Licenses" in content
    assert "Product Skill" in content
    assert "Marketing Log" not in content
    assert "MARKETING-LOG" not in content
    assert "LLM Ready" in content
    assert "--basetemp" not in content


def test_root_conftest_basetemp_anchor():
    """Verify root conftest.py anchors basetemp to config.rootpath / '.pytest_temp' (T-20261114-932985855)."""
    root_conftest = REPO_ROOT / "conftest.py"
    assert root_conftest.is_file(), "Root conftest.py must exist"
    content = root_conftest.read_text(encoding="utf-8")
    assert "pytest_configure" in content
    assert '".pytest_temp"' in content


def test_policy_p022_product_skill_and_llm_entrypoints():
    """Verify Policy P-022 files (SKILL.md, llm.txt, llms.txt) exist and stay aligned."""
    skill_md = REPO_ROOT / "SKILL.md"
    llm_txt = REPO_ROOT / "llm.txt"
    llms_txt = REPO_ROOT / "llms.txt"
    assert skill_md.is_file(), "SKILL.md must exist for Policy P-022"
    assert llm_txt.is_file(), "llm.txt must exist for Policy P-022"
    assert llms_txt.is_file(), "llms.txt must exist for Policy P-022"

    skill_text = skill_md.read_text(encoding="utf-8")
    assert "python -m KnowledgeDigest ingest" in skill_text
    assert "python -m KnowledgeDigest search-all" in skill_text
    assert "/doc/<id>" in skill_text

    llms_text = llms_txt.read_text(encoding="utf-8")
    assert "Last-checked:" in llms_text
    assert "SKILL.md" in llms_text
    assert "https://github.com/open201miles/sqlite-transit-sync" in llms_text


def test_visual_assets_and_readme_accuracy():
    """Verify GUI screenshot and CLI SVG preview exist and READMEs document real CLI/web routes."""
    gui_png = REPO_ROOT / "assets" / "gui-preview.png"
    term_svg = REPO_ROOT / "assets" / "terminal-workflow.svg"
    assert gui_png.is_file() and gui_png.stat().st_size > 1000
    assert term_svg.is_file() and term_svg.stat().st_size > 500
    assert "<svg" in term_svg.read_text(encoding="utf-8")

    en_readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    de_readme = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")
    for text in (en_readme, de_readme):
        assert "assets/gui-preview.png" in text
        assert "assets/terminal-workflow.svg" in text
        assert "SKILL.md" in text
        assert "python -m KnowledgeDigest ingest" in text
        assert "python -m KnowledgeDigest search-all" in text
        assert "/doc/<id>" in text
        assert "/document/<id>" not in text
        assert "Geiger" in text
        assert "open201miles/sqlite-transit-sync" in text


def test_bilingual_navigation_parity_18_points():
    """Verify the 18 section anchor IDs used by the navigation remain present in both READMEs."""
    en_readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    de_readme = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    for i in range(1, 19):
        anchor = f'<a id="sec-{i:02d}"></a>'
        assert anchor in en_readme, f"Missing {anchor} in README.md"
        assert anchor in de_readme, f"Missing {anchor} in README_de.md"
