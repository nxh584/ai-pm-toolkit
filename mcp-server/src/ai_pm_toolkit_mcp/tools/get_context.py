"""Tool handler for loading user project context docs."""

from __future__ import annotations

from pathlib import Path

from ..utils import get_toolkit_root, read_markdown_file

VALID_CONTEXT_TYPES = {"my", "user", "product", "project"}


def _candidates(project_root: Path, context_type: str) -> list[Path]:
    """Places a context doc may live, most specific first.

    The guided setup writes a single `my-context.md` to the project root;
    the fuller templates live in `context-docs/`.
    """
    filename = f"{context_type}-context.md"
    return [project_root / "context-docs" / filename, project_root / filename]


async def handle_get_context(type: str, project_path: str) -> str:
    """Load a context document from a user's project path."""
    context_type = type.strip().lower()
    if context_type not in VALID_CONTEXT_TYPES:
        supported = ", ".join(sorted(VALID_CONTEXT_TYPES))
        return f"Unsupported context type `{type}`. Supported values: {supported}."

    project_root = Path(project_path).expanduser().resolve()
    candidates = _candidates(project_root, context_type)

    for path in candidates:
        if path.is_file():
            content = read_markdown_file(path)
            return f"Loaded `{context_type}` context from `{path}`.\n\n{content}"

    looked_in = "\n".join(f"- `{path}`" for path in candidates)
    if context_type == "my":
        hint = "Run the toolkit's guided setup (SETUP.md) to create `my-context.md`."
    else:
        template_path = get_toolkit_root() / "context-docs" / f"{context_type}-context.md"
        hint = f"You can start from the toolkit template at:\n- `{template_path}`"
    return f"Context file not found. Looked in:\n{looked_in}\n\n{hint}"
