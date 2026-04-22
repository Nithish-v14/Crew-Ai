import os
from crewai import Agent, Task, Crew
from crewai.llm import LLM

os.environ["GEMENI_API_KEY"] = "AIzaSyDIIzoSGMnGeNUJXEIpaCR8MlbCZ6kfLIY"
    
llm = LLM(
    model="gemini/gemini-1.0-pro",
    temperature=0.7
)

researcher = Agent(
    role="Researcher",
    goal="Find simple information about AI",
    backstory="You explain things simply",
    llm=llm
)

writer = Agent(
    role="Writer",
    goal="Write easy explanation",
    backstory="You simplify topics",
    llm=llm
)

task1 = Task(
    description="Find basic info about Artificial Intelligence",
    agent=researcher,
    expected_output="Simple bullet points about AI"
)

task2 = Task(
    description="Explain AI in simple words",
    agent=writer,
    expected_output="Beginner-friendly explanation"
)

# 🔹 Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[task1, task2],
    verbose=True
)

# 🔹 Run
result = crew.kickoff()
print(result)
