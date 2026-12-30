from crewai import Agent, Task, Crew
from dotenv import load_dotenv

# Load OPENAI_API_KEY and MODEL from your .env file
load_dotenv()

# 1. Ask the user for a city
city = input("Which city? ")

# 2. Create the Travel Planner Agent
planner = Agent(
    role="Friendly Local Travel Planner",
    goal="Suggest 3 must-visit places in {city} with short, helpful tips.",
    backstory=(
        "You are an experienced travel guide who helps first-time visitors "
        "enjoy a city without feeling overwhelmed. You give short, clear, "
        "and exciting recommendations instead of long essays."
    ),
    verbose=True,
)

# 3. Create one Task for the agent
task = Task(
    description=(
        "Suggest exactly 3 must-visit places in {city}. "
        "For each place, write one short sentence explaining what it is "
        "and a quick tip (like the best time to visit)."
    ),
    expected_output=(
        "A clean numbered list of exactly 3 places in this format:\n"
        "1. Place Name - short description and quick tip\n"
        "2. Place Name - short description and quick tip\n"
        "3. Place Name - short description and quick tip"
    ),
    agent=planner,
)

# 4. Assemble the Crew and run it
crew = Crew(agents=[planner], tasks=[task])
result = crew.kickoff(inputs={"city": city})

print("\n" + str(result))