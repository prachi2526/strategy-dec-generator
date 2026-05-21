from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def research_company(company: str, problem: str) -> dict:
    queries = [
        f"{company} company overview revenue business model 2024",
        f"{company} {problem} challenges issues analysis",
        f"{company} competitors market position industry trends",
    ]

    all_results = []

    for query in queries:
        response = client.search(
            query=query,
            max_results=3,
            include_raw_content=False
        )
        for r in response["results"]:
            all_results.append({
                "title": r["title"],
                "url":   r["url"],
                "content": r["content"]
            })

    return {
        "company": company,
        "problem": problem,
        "sources": all_results
    }