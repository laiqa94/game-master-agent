# agents/__init__.py
"""
Agents package initializer.

This module exposes all available game agents and compatibility placeholders.
"""

# Core agent imports
from .game_base_agent import Agent
from .game_narrator_agent import NarratorAgent
from .game_monster_agent import MonsterAgent
from .game_item_agent import ItemAgent

# ----------------------------------------------------------------------
# Placeholder Classes for Compatibility
# (Replace with actual implementations if needed)
# ----------------------------------------------------------------------

class Runner:
    """Placeholder Runner class for game execution control."""
    pass


class OpenAIChatCompletionsModel:
    """Placeholder model wrapper for OpenAI Chat Completions."""
    pass

# Exported symbols
__all__ = [
    "Agent",
    "NarratorAgent",
    "MonsterAgent",
    "ItemAgent",
    "Runner",
    "OpenAIChatCompletionsModel",
]
