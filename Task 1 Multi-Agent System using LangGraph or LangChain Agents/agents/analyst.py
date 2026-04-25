from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
import os

def create_llm():
    # Keep using free HuggingFace API model
    endpoint = HuggingFaceEndpoint(
        repo_id="meta-llama/Llama-3.2-1B-Instruct",
        task="text-generation",
        huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
        temperature=0.1,
        max_new_tokens=500,
        timeout=60
    )
    return ChatHuggingFace(llm=endpoint)

def analyst_agent(data, llm):

    if data["status"] == "error":
        return f"""
Data collection failed for {data['company']}.

Reason:
{data['raw_data']}

Please try again later or refine the query.
"""

    prompt = f"""
You are a financial analyst.

STRICT RULES:
- ONLY use the provided data
- DO NOT generate or assume any numbers unless they are EXACTLY present in the data
- For EVERY number, you MUST include the exact line from the data as evidence
- If you cannot find explicit supporting text, DO NOT include that information

Output format:

Summary:
- Point (Evidence: "exact text from data")

Key Insights:
- Insight (Evidence: "exact supporting text")

Risks:
- Risk (Evidence: "exact supporting text")

If no reliable data:
"Insufficient data for detailed analysis"

Data:
{data['raw_data']}
"""

    return llm.invoke(prompt).content
