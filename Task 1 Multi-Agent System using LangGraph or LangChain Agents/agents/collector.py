def data_collector(company, search_tool):
    query = f"{company} latest news financial performance key developments"
    
    try:
        data = search_tool.run(query)

        # Detect failure patterns
        if not data or "error" in data.lower() or "bad request" in data.lower():
            return {
                "company": company,
                "status": "error",
                "raw_data": "Data collection failed."
            }

        return {
            "company": company,
            "status": "success",
            "raw_data": data[:1500]
        }

    except Exception as e:
        return {
            "company": company,
            "status": "error",
            "raw_data": str(e)
        }
