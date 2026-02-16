from pydantic_ai import Agent

agent = Agent(model="ollama:llama3")
result = agent.run_sync("hello")

print(result.output)
