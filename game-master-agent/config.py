# config.py
import os
from dotenv import load_dotenv, find_dotenv
from agents import AsyncOpenAI, OpenAIChatCompletionsModel

# -------------------------------
# Load Environment Variables
# -------------------------------
load_dotenv(find_dotenv())

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "❌ OPENAI_API_KEY is not set. Please add it to your .env file."
    )

# -------------------------------
# OpenAI Client Configuration
# -------------------------------
external_client = AsyncOpenAI(
    api_key="OPENAI_API_KEY",
    base_url="https://openrouter.ai/api/v1"
)
model = OpenAIChatCompletionsModel(model="google/gemini-2.0-flash-exp:free",
    openai_client=external_client)  # Change to "gemini-2.0-flash" if you want a faster/cheaper option
AGENT_TEMPERATURE = 0.7

# -------------------------------
# Game Settings
# -------------------------------
PLAYER_STARTING_HP = 10
MONSTER_STARTING_HP = 5

PLAYER_ATTACK_DAMAGE = 2
MONSTER_ATTACK_DAMAGE = 3

PLAYER_HIT_THRESHOLD = 8
MONSTER_HIT_THRESHOLD = 10

DICE_SIDES = 20

# -------------------------------
# Starting State
# -------------------------------
STARTING_LOCATION = "Whispering Woods"
STARTING_INVENTORY = []
