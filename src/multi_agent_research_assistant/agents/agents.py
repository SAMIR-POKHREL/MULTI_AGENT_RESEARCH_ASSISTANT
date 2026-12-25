from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from ..tools.tools import websearch,scrape_url
from dotenv import load_dotenv
from langchain_cohere import ChatCohere
load_dotenv()

# model 
llm=ChatGroq(model="openai/gpt-oss-120b",temperature=0)
# llm=ChatCohere(model="command-a-03-2025",temperature=0)

# first agent for searching urls and titles and snippets
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[websearch],
        
    )

# second agent for reader agent to extract content from websites
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        
    )

# lets make some chain for making reports from the given scraped texts
writer_prompt=ChatPromptTemplate.from_messages([
    ("system","You are an expert research writer.write clear structured and insightful reports."),
    ("human","""Write a detailed research report on the topic below.
    
    Topic:{topic}

    Research Gathered:{research}

    Structure the report as :
    -Introduction
    -Key findings (minimum 3 well-explained points)
    -Conclusion
    -Sources(list all Urls found in the research)

    Be detailed , factual and professional."""),
])


writer_chain=writer_prompt | llm | StrOutputParser()


# critique chain
critic_prompt=ChatPromptTemplate.from_messages([
    ("system","you are a sharp and constructive research critic.Be hones  and sepecific"),
    ("human","""Review the research report below and evaluate it 
    strictly .

    Report:{report}

    Respond in this exact format:
    
    Score:X/10

    Strengths:X/10

    Strengths:
    -...
    -...

    Areas to Imporve:
    -...
    -...


    One line verdict:..."""),
])

critic_chain=critic_prompt | llm | StrOutputParser()