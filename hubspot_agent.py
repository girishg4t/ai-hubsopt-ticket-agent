import os
import requests
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.tools import Tool

load_dotenv()

HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")

# -------- Tool Function --------


def create_ticket(title: str, description: str) -> str:
    """Create a support ticket in HubSpot."""

    url = "https://api.hubapi.com/crm/v3/objects/tickets"

    headers = {
        "Authorization": f"Bearer {HUBSPOT_TOKEN}",
        "Content-Type": "application/json",
    }

    payload = {
        "properties": {
            "subject": title,
            "content": description,
            "hs_pipeline": "0",
            "hs_pipeline_stage": "1",
        }
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 201:
        data = response.json()
        return f"Ticket created! ID: {data['id']}"
    else:
        return f"Failed: {response.text}"


# -------- Wrap Tool --------

create_ticket_tool = Tool(create_ticket)

# -------- AI Agent --------

agent = Agent(
    model="ollama:llama3.1",
    tools=[create_ticket],
    system_prompt="""
You are a customer support assistant.
When asked to create a ticket, extract title and description
and use the create_ticket tool.
""",
)

# -------- Run locally --------

if __name__ == "__main__":
    print("HubSpot Ticket Agent\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        result = agent.run_sync(user_input)
        print("Agent:", result.output)
