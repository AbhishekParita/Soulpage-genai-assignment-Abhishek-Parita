from langchain_core.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun

def ddg_search(query):
    search = DuckDuckGoSearchRun()
    try:
        return search.run(query)
    except:
        return "No information found."

def create_tools(retriever):
    def retriever_search(query):
        docs = retriever.invoke(query)
        return "\n".join([doc.page_content for doc in docs])

    search_tool = Tool(
        name="DuckDuckGo Search",
        func=ddg_search,
        description="Useful for general factual information and recent events"
    )

    retriever_tool = Tool(
        name="Local Knowledge Base",
        func=retriever_search,
        description="Useful for stored internal knowledge"
    )

    return [search_tool, retriever_tool]