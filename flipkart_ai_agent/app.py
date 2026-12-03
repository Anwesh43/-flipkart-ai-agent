from agents.flipkart_ai_agent import analyseFlipkartTools
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = sys.argv[1:]
    asyncio.run(analyseFlipkartTools(prompt = prompt))
