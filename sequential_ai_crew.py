from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process

# Load environment variables
load_dotenv()

# Agent 1: Research Analyst
researcher = Agent(
    role="Research Analyst",
    goal="Gather accurate information about the future of AI Agents in 2025.",
    backstory="""
    You are a senior technology researcher with 15 years of experience.
    You focus on factual information, market trends, and verified data.
    """,
    verbose=True,
    allow_delegation=False
)

# Agent 2: Technical Content Writer
writer = Agent(
    role="Technical Content Writer",
    goal="Transform research findings into an engaging blog article.",
    backstory="""
    You are an award-winning technical writer who converts
    complex concepts into easy-to-understand content.
    """,
    verbose=True,
    allow_delegation=False
)

# Agent 3: Senior Content Editor
editor = Agent(
    role="Senior Content Editor",
    goal="Improve readability, grammar, and consistency.",
    backstory="""
    You are a professional editor who ensures content
    is polished and publication-ready.
    """,
    verbose=True,
    allow_delegation=False
)

# Task 1: Research
research_task = Task(
    description="""
    Research the topic:
    The Future of AI Agents in 2025

    Include:
    - Definition
    - Key Trends
    - Benefits
    - Challenges
    - Real-world Applications
    """,
    expected_output="A detailed research report.",
    agent=researcher
)

# Task 2: Writing
writing_task = Task(
    description="""
    Using the research report,
    write a 600-word blog article.
    """,
    expected_output="A blog article in Markdown format.",
    agent=writer
)

# Task 3: Editing
editing_task = Task(
    description="""
    Review the article and improve:
    - Grammar
    - Clarity
    - Flow
    - Consistency
    """,
    expected_output="A publication-ready article.",
    agent=editor
)

# Crew
crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, writing_task, editing_task],
    process=Process.sequential,
    verbose=True
)

# Run
if __name__ == "__main__":
    print("Starting Sequential AI Crew Pipeline...")
    result = crew.kickoff()
    print("\nFINAL OUTPUT:\n")
    print(result)