import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()

# Tool & Model Setup
search_tool = SerperDevTool()
my_llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

# Agents
researcher = Agent(
    role='Senior Research Analyst',
    goal='Find accurate information about {topic} from the internet.',
    backstory="Expert researcher known for finding data from reliable sources.",
    tools=[search_tool],
    llm=my_llm,
    verbose=True,
    handle_parsing_errors=True
)

fact_checker = Agent(
    role='Fact-Checking Specialist',
    goal='Verify the accuracy of the data and the credibility of the sources.',
    backstory="Critical thinker who ensures only reliable facts proceed to writing.",
    llm=my_llm,
    verbose=True,
    handle_parsing_errors=True
)

writer = Agent(
    role='Professional Content Writer',
    goal='Write a high-quality Markdown article based on verified data.',
    backstory="Skilled writer who excels at creating structured, easy-to-read content.",
    llm=my_llm,
    verbose=True,
    handle_parsing_errors=True
)

# Tasks
research_task = Task(
    description="Find 5 key facts about {topic} with source URLs.",
    expected_output="A report with 5 facts and URLs.",
    agent=researcher
)

fact_check_task = Task(
    description="Verify the 5 facts and URLs provided. Filter out misinformation.",
    expected_output="A list of verified facts and sources.",
    agent=fact_checker
)

write_task = Task(
    description="Write a professional Markdown article about {topic} with references.",
    expected_output="A complete Markdown article.",
    agent=writer,
    output_file="research_report.md"
)

# Crew
crew = Crew(
    agents=[researcher, fact_checker, writer],
    tasks=[research_task, fact_check_task, write_task],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    print("### Starting Research via Terminal... ###")
    result = crew.kickoff(inputs={'topic': 'Future of AI in Sri Lanka'})
    print(result)