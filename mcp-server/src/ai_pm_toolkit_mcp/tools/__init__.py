"""MCP tool definitions and handler registration."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Awaitable, Callable

try:
    from mcp.types import Tool
except ModuleNotFoundError:  # pragma: no cover - local fallback before dependency install
    @dataclass
    class Tool:  # type: ignore[override]
        name: str
        description: str
        inputSchema: dict[str, Any]

from .build_session import handle_build_session
from .get_context import handle_get_context
from .get_prompt import handle_get_prompt
from .get_skill import handle_get_skill
from .list_toolkit import handle_list_toolkit

Handler = Callable[..., Awaitable[str]]

TOOLS: list[tuple[Tool, Handler]] = [
    (
        Tool(
            name="get_prompt",
            description=(
                "Get one of the toolkit's task prompts, such as define-success or "
                "interview-synthesis, by category and name. Use when the PM wants a "
                "specific prompt; call list_toolkit first if you do not know the name."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": ["problem-shaping", "prototyping", "research", "evaluation"],
                        "description": "The prompt category",
                    },
                    "name": {
                        "type": "string",
                        "description": "The prompt filename without .md extension",
                    },
                },
                "required": ["category", "name"],
            },
        ),
        handle_get_prompt,
    ),
    (
        Tool(
            name="get_skill",
            description=(
                "Get a toolkit skill (problem-shaping, context-curation, prototyping, "
                "evaluation, ship-or-kill or user-research) and follow it for the task. "
                "Use when the PM's request matches a skill and the skill is not already "
                "installed in this tool."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "The skill name (e.g. problem-shaping, prototyping)",
                    }
                },
                "required": ["name"],
            },
        ),
        handle_get_skill,
    ),
    (
        Tool(
            name="get_context",
            description=(
                "Read the PM's context doc (my, user, product or project) from their "
                "project folder. Use before substantial product work, such as a spec or "
                "a build, so the output reflects their real users and constraints. "
                "Looks in context-docs/ and then the project root."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "type": {
                        "type": "string",
                        "enum": ["my", "user", "product", "project"],
                        "description": "Which context doc to read. 'my' is the single doc created by the guided setup.",
                    },
                    "project_path": {
                        "type": "string",
                        "description": "Absolute path to the PM's project folder",
                    },
                },
                "required": ["type", "project_path"],
            },
        ),
        handle_get_context,
    ),
    (
        Tool(
            name="list_toolkit",
            description=(
                "List the toolkit's prompts, skills, workflows and templates with a "
                "one-line description of each. Use when you need to find the right "
                "component for the PM's task or they ask what the toolkit offers."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "section": {
                        "type": "string",
                        "enum": ["prompts", "skills", "workflows", "templates", "all"],
                        "description": "Which section to list. Use 'all' for full overview.",
                        "default": "all",
                    }
                },
                "required": [],
            },
        ),
        handle_list_toolkit,
    ),
    (
        Tool(
            name="build_session",
            description=(
                "Combine a skill, the PM's context docs and a prompt into one session "
                "brief. Use when the PM wants a complete starting brief for a focused "
                "piece of work, or wants a brief to paste into another tool."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "skill": {
                        "type": "string",
                        "description": "Skill name, for example problem-shaping",
                    },
                    "context_types": {
                        "type": "array",
                        "items": {
                            "type": "string",
                            "enum": ["my", "user", "product", "project"],
                        },
                        "description": "Which context docs to inject",
                    },
                    "prompt_category": {
                        "type": "string",
                        "enum": ["problem-shaping", "prototyping", "research", "evaluation"],
                        "description": "Category of the prompt to use as the task",
                    },
                    "prompt_name": {
                        "type": "string",
                        "description": "Name of the prompt to use as the task",
                    },
                    "project_path": {
                        "type": "string",
                        "description": "Absolute path to the PM's project folder",
                    },
                },
                "required": [
                    "skill",
                    "context_types",
                    "prompt_category",
                    "prompt_name",
                    "project_path",
                ],
            },
        ),
        handle_build_session,
    ),
]

__all__ = ["TOOLS"]
