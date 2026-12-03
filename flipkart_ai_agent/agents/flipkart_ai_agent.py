from pydantic_ai import Agent 
from prompts.flipkart_prompt import SYSTEM_PROMPT
from tools.flipkart_tools import getTools
from dotenv import load_dotenv 

load_dotenv()

agent = Agent(
    model = 'openai:gpt-5.2',
    system_prompt = SYSTEM_PROMPT,
    tools = getTools()
)

async def analyseFlipkartTools(query : str):
    async with agent.run_stream(query) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')