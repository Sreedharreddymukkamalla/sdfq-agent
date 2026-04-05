# serve.py
import os
import uvicorn

from a2a.server.apps import A2AStarletteApplication
from a2a.types import AgentCard, AgentSkill, AgentCapabilities
from executor import AnimeAgentExecutor

AGENT_URL = os.getenv("AGENT_PUBLIC_URL", "")
PORT = int(os.getenv("PORT", 9000))

agent_card = AgentCard(
    name="Anime Finder Agent",
    description="An expert otaku assistant for discovering anime by genre, mood, or similar shows.",
    url=AGENT_URL,
    version="1.0.0",
    defaultInputModes=["text"],
    defaultOutputModes=["text"],
    capabilities=AgentCapabilities(streaming=False),
    skills=[
        AgentSkill(
            id="find_anime",
            name="Find anime",
            description="Recommends anime based on genre, mood, or shows the user already likes.",
            inputModes=["text"],
            outputModes=["text"],
            tags=["anime", "recommendation"],
        )
    ],
)

app = A2AStarletteApplication(
    agent_card=agent_card,
    http_handler=AnimeAgentExecutor(),
)

if __name__ == "__main__":
    uvicorn.run(app.build(), host="0.0.0.0", port=PORT)