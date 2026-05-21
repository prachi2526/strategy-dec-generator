from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.2,
    api_key=os.getenv("GROQ_API_KEY")
)

def build_strategy(research_data: dict) -> dict:
    company = research_data["company"]
    problem = research_data["problem"]
    sources_text = "\n\n".join([
        f"Source: {s['title']}\n{s['content']}"
        for s in research_data["sources"]
    ])

    prompt = PromptTemplate(
        input_variables=["company", "problem", "sources"],
        template="""
You are a BCG strategy consultant. Based on the research below, produce a structured
strategy briefing for {company} regarding: {problem}

Research:
{sources}

Respond in this EXACT format with these exact headers:

SITUATION:
[2-3 sentences describing the current state of the company and market]

COMPLICATION:
[2-3 sentences describing the core problem and why it matters now]

RESOLUTION:
[3 specific, actionable recommendations numbered 1, 2, 3]

KEY FACTS:
[5 bullet points of the most important data points from the research, each starting with •]

EXECUTIVE SUMMARY:
[1 paragraph, 3-4 sentences, suitable for a C-suite audience]
"""
    )

    formatted_prompt = prompt.format(
        company=company,
        problem=problem,
        sources=sources_text
    )

    response = llm.invoke(formatted_prompt)
    response_text = response.content

    sections = {}
    current_key = None
    current_lines = []

    for line in response_text.strip().split("\n"):
        line = line.strip()
        if line in ["SITUATION:", "COMPLICATION:", "RESOLUTION:", "KEY FACTS:", "EXECUTIVE SUMMARY:"]:
            if current_key:
                sections[current_key] = "\n".join(current_lines).strip()
            current_key = line.replace(":", "").strip()
            current_lines = []
        elif current_key:
            current_lines.append(line)

    if current_key:
        sections[current_key] = "\n".join(current_lines).strip()

    return {
        "company": company,
        "problem": problem,
        "sections": sections,
        "sources": research_data["sources"]
    }