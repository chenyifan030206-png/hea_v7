from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_required_files_exist():
    required = [
        ROOT / "environment.yml",
        ROOT / "pyproject.toml",
        ROOT / "configs" / "project_guardrails.yaml",
        ROOT / "scripts" / "preflight_check.py",
        ROOT / "src" / "hea_v7" / "__init__.py",
    ]
    for path in required:
        assert path.exists(), f"Missing required file: {path}"


def test_dataset_folder_exists():
    assert (ROOT / "dataset").exists(), "dataset/ folder must exist"
