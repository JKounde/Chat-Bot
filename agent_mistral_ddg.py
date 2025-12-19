#!/usr/bin/env python3
from smolagents import ToolCallingAgent, LiteLLMModel, DuckDuckGoSearchTool

def main():
    model = LiteLLMModel(
        model_id="ollama/mistral:latest",
        api_base="http://localhost:11434",
        temperature=0.2,
        max_tokens=700,
    )

    agent = ToolCallingAgent(
        model=model,
        tools=[DuckDuckGoSearchTool()],
        max_steps=6,
        verbosity_level=0,   # coupe "Step", "Observations", etc.
    )

    print("Chat (Mistral + recherche). Tape 'bye' pour quitter.")
    while True:
        q = input("> ").strip()
        if q.lower() in ("bye", "quit", "exit"):
            print("Bye 👋")
            break
        print(agent.run(q))

if __name__ == "__main__":
    main()
