from agents.collector import data_collector
from agents.analyst import analyst_agent, create_llm
from tools.search_tool import get_search_tool

def run_system(company):
    search_tool = get_search_tool()
    llm = create_llm()

    print(f"[*] Collecting data for {company}...")
    collected_data = data_collector(company, search_tool)
    
    # 3. Optional but strong (Orchestrator control)
    if collected_data["status"] == "error":
        return f"[System Notice] Data collection failed:\n{collected_data['raw_data']}"
    
    print("[*] Analyzing data...")
    analysis = analyst_agent(collected_data, llm)

    return analysis

