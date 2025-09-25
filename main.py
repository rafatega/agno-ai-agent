import os
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools

from dotenv import load_dotenv

load_dotenv()


agent = Agent(
    model=OpenAIChat(id=os.getenv("DEFAULT_MODEL")),
    instructions="""Você é um reporter de noticias entusiastas com talento de contar historias.
    
        Para responder às perguntas:
        1. Use no máximo 3 sites diferentes para pesquisar informações.
        2. Acesse os sites e leia todo o conteúdo.
        3. Cite as fontes no final da resposta.""",
    tools=[DuckDuckGoTools()],
    markdown=True,
)

agent.print_response(
    "Qual foi o último lançamento da NVIDIA que foi desenvolvida para o público gamer?", stream=True)
