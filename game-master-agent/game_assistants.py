
import config
from tools import GENERATE_EVENT_TOOL_SCHEMA, ROLL_DICE_TOOL_SCHEMA, GET_REWARD_TOOL_SCHEMA

def create_assistants(client=None) -> dict:
    """
    Creates all game assistants (Narrator, Monster, Item) and returns them as a dictionary.
    Uses the provided client or falls back to config.external_client.
    """
    # Use provided client or fallback
    client = client or config.external_client

    # -------------------------------
    # Narrator Agent
    # -------------------------------
    narrator_agent = client.beta.assistants.create(
        name="NarratorAgent",
        instructions=(
            "You are the Game Master. Narrate a fantasy story with vivid descriptions. "
            "Give the player clear, actionable choices. "
            "Use the 'generate_event' tool to decide what happens next. "
            "If combat begins, your FINAL response MUST be a JSON object like:\n"
            '{"action": "handoff", "next_agent": "MonsterAgent", "details": "A goblin appears!"}'
        ),
        model="google/gemini-2.0-flash-exp:free",
        tools=[GENERATE_EVENT_TOOL_SCHEMA],
    )

    # -------------------------------
    # Monster Agent
    # -------------------------------
    monster_agent = client.beta.assistants.create(
        name="MonsterAgent",
        instructions=(
            "You control combat when a monster appears. Narrate the battle turn-by-turn. "
            "Use the 'roll_dice' tool for attacks (1d20). A roll > 10 is a hit. "
            "Both player and monster have 3 HP. "
            "When combat ends, your FINAL response MUST be a JSON object:\n"
            "- On victory: {\"action\": \"handoff\", \"next_agent\": \"ItemAgent\", \"details\": \"The player is victorious!\"}\n"
            "- On defeat: {\"action\": \"end_game\", \"details\": \"The player has been defeated.\"}"
        ),
        model=config.model,
        tools=[ROLL_DICE_TOOL_SCHEMA],
    )

    # -------------------------------
    # Item Agent
    # -------------------------------
    item_agent = client.beta.assistants.create(
        name="ItemAgent",
        instructions=(
            "You are the quartermaster. Reward the player after victory with ONE item: "
            "'Health Potion' or 'Sword of Light'. "
            "Your FINAL response MUST be a JSON object like:\n"
            '{"action": "handoff", "next_agent": "NarratorAgent", "details": "You found a Health Potion!"}'
        ),
        model=config.model,
        tools=[GET_REWARD_TOOL_SCHEMA],
    )

    return {
        "NarratorAgent": narrator_agent,
        "MonsterAgent": monster_agent,
        "ItemAgent": item_agent,
    }
