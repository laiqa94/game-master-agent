import chainlit as cl
import asyncio
from game_agents.game_narrator_agents import NarratorAgent
from game_agents.game_monster_agents import MonsterAgent
from game_agents.game_item_agents import ItemAgent

import tool
import config

# --- Initialize agents (already instances, no need for parentheses) ---
narrator_agent = NarratorAgent
monster_agent = MonsterAgent
item_agent = ItemAgent

# --- Player state (global for session) ---
player_hp = config.PLAYER_STARTING_HP


@cl.on_chat_start
async def start_chat():
    """Send the intro message when the chat starts."""
    await cl.Message(
        content=(
            "⚔️ **Greetings, Adventurer!**\n\n"
            "You find yourself at the edge of the **Whispering Woods**, a place of ancient magic and forgotten secrets.\n"
            "Local legends speak of a lost artifact, the **Sunstone**, hidden deep within. "
            "It is said to have the power to heal the blighted lands.\n\n"
            "Before you lies a fork in the path:\n"
            "- To your **left**, a narrow trail disappears into the dark, gnarled trees.\n"
            "- To your **right**, the path follows a murmuring stream.\n\n"
            "**What do you do?** (e.g., `Go left into the trees` or `Follow the stream to the right`)"
        )
    ).send()


@cl.on_message
async def main(message: cl.Message):
    """Main game loop for processing player input."""
    global player_hp

    try:
        workflow_results = []

        # Each turn spawns a fresh monster (if any event triggers it)
        monster_hp = config.MONSTER_STARTING_HP

        # 1) Generate event (use player's message if the tool supports it)
        try:
            event = tool.generate_event(message.content)
        except TypeError:
            event = tool.generate_event()

        # 2) Narrator describes the event
        try:
            if hasattr(narrator_agent, "narrate_event"):
                narrator_response = await narrator_agent.narrate_event(event)
            elif hasattr(narrator_agent, "describe_event"):
                narrator_response = await narrator_agent.describe_event(event)
            else:
                narrator_response = f"You encounter: {event}"
        except TypeError:
            if hasattr(narrator_agent, "narrate_event"):
                narrator_response = narrator_agent.narrate_event(event)
            elif hasattr(narrator_agent, "describe_event"):
                narrator_response = narrator_agent.describe_event(event)
            else:
                narrator_response = f"You encounter: {event}"

        workflow_results.append({
            "agent": "NarratorAgent",
            "description": "Narrates the story progress.",
            "response": f"**Event:** {event}\n\n{narrator_response}"
        })

        # 3) If there's a monster in the event, enter combat
        if any(w in event.lower() for w in ("monster", "goblin", "ogre", "beast")):
            combat_log = "⚔️ **Battle begins!**\n"

            while player_hp > 0 and monster_hp > 0:
                # --- Player's attack ---
                player_roll = tool.roll_dice(config.DICE_SIDES)
                if player_roll >= config.PLAYER_HIT_THRESHOLD:
                    monster_hp -= config.PLAYER_ATTACK_DAMAGE
                    combat_log += f"🗡️ You hit! (Monster HP: {max(monster_hp, 0)})\n"
                else:
                    combat_log += "🗡️ You missed!\n"

                if monster_hp <= 0:
                    break

                # --- Monster's attack ---
                monster_roll = tool.roll_dice(config.DICE_SIDES)
                if monster_roll >= config.MONSTER_HIT_THRESHOLD:
                    player_hp -= config.MONSTER_ATTACK_DAMAGE
                    monster_action = await monster_agent.describe_attack(True, config.MONSTER_ATTACK_DAMAGE)
                    combat_log += f"👹 {monster_action} (Your HP: {max(player_hp, 0)})\n"
                else:
                    monster_action = await monster_agent.describe_attack(False)
                    combat_log += f"👹 {monster_action}\n"

            # Log combat outcome
            workflow_results.append({
                "agent": "MonsterAgent",
                "description": "Manages the combat phase.",
                "response": combat_log
            })

            # 4) Reward if player wins, else Game Over
            if monster_hp <= 0:
                reward = tool.get_reward()
                reward_call = item_agent.announce_reward(reward)
                if asyncio.iscoroutine(reward_call):
                    reward_response = await reward_call
                else:
                    reward_response = reward_call

                workflow_results.append({
                    "agent": "ItemAgent",
                    "description": "Grants rewards to the player.",
                    "response": reward_response
                })
            else:
                workflow_results.append({
                    "agent": "GameMaster",
                    "description": "Game Over.",
                    "response": "💀 You have been defeated. Game Over!"
                })

        # 5) Send results to chat in order
        for i, result in enumerate(workflow_results):
            await cl.Message(
                author=result["agent"],
                content=f"*{result['description']}*\n\n{result['response']}"
            ).send()

            if i < len(workflow_results) - 1:
                await cl.Message(content="**🔄 Next phase...**").send()
                await asyncio.sleep(0.5)

        await cl.Message(
            content="**Turn Complete!** Type your next action to continue the adventure."
        ).send()

    except Exception as e:
        await cl.Message(content=f"❌ An error occurred: {e}").send()
