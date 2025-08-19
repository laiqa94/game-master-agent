import random

# =========================
# --- Tool Functions ---
# =========================

def roll_dice(sides: int = 20, count: int = 1) -> int:
    """
    Simulates rolling one or more dice.

    Args:
        sides (int): Number of sides on each die (default is 20).
        count (int): Number of dice to roll (default is 1).

    Returns:
        int: The sum of all dice rolled.
    """
    return sum(random.randint(1, sides) for _ in range(count))


def generate_event() -> str:
    """
    Generates a random in-game event to advance the story.

    Returns:
        str: A randomly selected event description.
    """
    events = [
        "You find a hidden chest containing a mysterious map.",
        "A monster jumps out from the shadows! Prepare for combat.",
        "A goblin appears from behind a tree! Battle begins.",
        "You discover an ancient, moss-covered ruin. It seems quiet.",
        "A traveling merchant offers to sell you a health potion.",
        "The path ahead is blocked by a raging river.",
        "A mysterious fog rolls in, obscuring your vision.",
        "You hear strange sounds coming from the darkness."
    ]
    return random.choice(events)


def get_reward() -> str:
    """
    Generates a reward after winning a combat encounter.

    Returns:
        str: A randomly selected reward item.
    """
    rewards = [
        "Health Potion",
        "Sword of Light",
        "Shield of Resilience",
        "Magic Ring",
        "Golden Coin",
        "Mysterious Scroll",
        "Enchanted Amulet",
        "Crystal Shard"
    ]
    return random.choice(rewards)


# =========================
# --- Tool Schemas ---
# =========================

ROLL_DICE_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "roll_dice",
        "description": "Roll one or more dice to determine an outcome.",
        "parameters": {
            "type": "object",
            "properties": {
                "sides": {
                    "type": "integer",
                    "description": "Number of sides on the die (e.g., 6, 20)."
                },
                "count": {
                    "type": "integer",
                    "description": "Number of dice to roll."
                },
            },
            "required": ["sides", "count"],
        },
    },
}

GENERATE_EVENT_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "generate_event",
        "description": "Generate a random event when the player explores or moves to a new area.",
        "parameters": {"type": "object", "properties": {}},
    },
}

GET_REWARD_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_reward",
        "description": "Generate a random reward item after winning a combat encounter.",
        "parameters": {"type": "object", "properties": {}},
    },
}
