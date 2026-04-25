# Company Intelligence Agentic System

This repository contains a Multi-Agent System built using LangChain. It orchestrates two specialized agents to perform a multi-step financial analysis task: collecting live real-world data and summarizing it without hallucinating.

## Architecture and Flow

The project utilizes a structured pipeline orchestrated by a central controller that ensures data integrity and prevents cascading failures.

### Architecture Diagram (Flow)
```text
[User Input] --> [Orchestrator]
                        |
                        v
               1. [Data Collector Agent] --> Uses DuckDuckGoSearchRun
                     (Fetches live news & financial info)
                        |
                        v
             (Raw Data / API Responses)
                        |
                        v
               2. [Validation Layer]  --> Checks for API failure, 401s, timeouts
                        |                 (Short-circuits to Error Notice if failed)
                        v
                 (Valid Data Dict)
                        |
                        v
                3. [Analyst Agent]  --> LLM (Llama 3.2 via HuggingFace)
           (Applies Strict Evidence-Based Prompting)
                        |
                        v
     [Final Summary, Key Insights, Risks with Evidence] --> [User]
```

### Components:
1. **Orchestrator (`orchestrator.py`)**: The central brain. It passes context, manages handoffs, and most importantly, serves as the Validation Layer between agents.
2. **Collector Agent (`agents/collector.py`)**: Leverages LangChain searching tools (DuckDuckGo). Designed to fail gracefully and return a structured dictionary (`{"status": "success"/"error", "raw_data": ...}`).
3. **Analyst Agent (`agents/analyst.py`)**: A LangChain-driven LLM with a highly constrained prompt that prevents guessing, generating fake metrics, or hallucinating. Every point made *must* be backed by directly quoted evidence.

## Prerequisites

- Python 3.9+
- A HuggingFace Account

## Setup and Installation

1. **Clone the repository** and navigate to the project directory.
2. **Setup virtual environment** (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # On Windows
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**:
   Create a `.env` file in the root directory and add your HuggingFace API key:
   ```env
   HUGGINGFACEHUB_API_TOKEN="your_hf_token_here"
   ```

## Usage

Run the main application interface:
```bash
python main.py
```
You will be prompted to enter a company name. The system will then autonomously collect data, validate it, analyze it, and output an evidence-backed intelligence report.
