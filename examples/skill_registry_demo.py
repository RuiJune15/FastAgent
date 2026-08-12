#!/usr/bin/env python3
"""Offline demo: register skills, route calls, and inspect errors.

Run:
    python examples/skill_registry_demo.py
"""

from __future__ import annotations

import asyncio
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from fastagent.skill import Skill, SkillRegistry


class GreetingSkill(Skill):
    """Return a simple greeting for a cleaned-up name."""

    name = "greet"
    description = "Return a greeting for the provided name"

    async def run(self, person_name: str) -> str:
        cleaned = " ".join(person_name.split()).strip()
        if not cleaned:
            raise ValueError("person_name cannot be empty")
        return f"Hello, {cleaned}!"


class DivideSkill(Skill):
    """Show how Skill.execute wraps runtime exceptions into ToolResult."""

    name = "divide"
    description = "Divide one number by another"

    async def run(self, dividend: float, divisor: float) -> float:
        return dividend / divisor


def format_result(label: str, result) -> str:
    """Format a ToolResult in a readable one-line summary."""
    if result.ok:
        return f"{label}: ok -> {result.output!r}"
    return f"{label}: error -> {result.error}"


async def main() -> None:
    registry = SkillRegistry()
    registry.register(GreetingSkill())
    registry.register(DivideSkill())

    print("Registered skills:", ", ".join(registry.list_skills()))
    print(format_result("greet", await registry.call("greet", person_name="FastAgent")))
    print(format_result("divide", await registry.call("divide", dividend=10, divisor=0)))
    print(format_result("missing", await registry.call("missing")))


if __name__ == "__main__":
    asyncio.run(main())
