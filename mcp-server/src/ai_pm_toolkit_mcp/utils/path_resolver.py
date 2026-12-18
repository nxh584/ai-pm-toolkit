"""Path resolution utilities for toolkit content."""

from __future__ import annotations

from pathlib import Path


def get_toolkit_root() -> Path:
    """Resolve the ai-pm-toolkit repository root from this package location."""
    root = Path(__file__).resolve().parents[4]
    if not root.exists():
        raise FileNotFoundError(f"Toolkit root could not be resolved. Expected path: {root}")
    return root


def _normalise_name(name: str) -> str:
    cleaned = name.strip()
    if cleaned.endswith(".md"):
        cleaned = cleaned[:-3]
    return cleaned


def _require_path(path: Path, resource_name: str) -> Path:
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"{resource_name} not found. Expected file at: {path}")
    return path


def get_prompt_path(category: str, name: str) -> Path:
    prompt_name = _normalise_name(name)
    prompt_path = get_toolkit_root() / "prompts" / category / f"{prompt_name}.md"
    return _require_path(prompt_path, "Prompt")


def get_skill_path(name: str) -> Path:
    """Resolve a skill in the Agent Skills layout: skills/<name>/SKILL.md."""
    skill_name = _normalise_name(name).removesuffix("/SKILL").strip("/")
    skill_path = get_toolkit_root() / "skills" / skill_name / "SKILL.md"
    return _require_path(skill_path, "Skill")


def list_skill_names() -> list[str]:
    """List skill folder names that contain a SKILL.md file."""
    skills_dir = get_toolkit_root() / "skills"
    if not skills_dir.is_dir():
        raise FileNotFoundError(f"Directory not found at: {skills_dir}")
    return sorted(
        entry.name
        for entry in skills_dir.iterdir()
        if entry.is_dir() and (entry / "SKILL.md").is_file()
    )


def get_workflow_path(name: str) -> Path:
    workflow_name = _normalise_name(name)
    workflow_path = get_toolkit_root() / "workflows" / f"{workflow_name}.md"
    return _require_path(workflow_path, "Workflow")


def get_template_path(name: str) -> Path:
    template_name = _normalise_name(name)
    template_path = get_toolkit_root() / "templates" / f"{template_name}.md"
    return _require_path(template_path, "Template")
