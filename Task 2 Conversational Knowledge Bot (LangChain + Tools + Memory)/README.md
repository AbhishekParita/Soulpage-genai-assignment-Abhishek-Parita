# Conversational Knowledge Bot 🤖

A smart, modular chatbot built using Python and LangChain. It uses a manual orchestration pattern to classify user queries and seamlessly route them to the appropriate tool (Web Search or Knowledge Retriever), before formatting a synthetic response using a Large Language Model (LLM).

---

## 🏗️ Architecture Flow

The application uses an explicit, logical routing graph rather than relying strictly on the LLM to recursively call tools. This preserves stability and prevents context-length crashing on free-tier APIs.


## 🛠️ Components & Tools

*   **LLM (Language Model):** `meta-llama/Meta-Llama-3-8B-Instruct` via Hugging Face Serverless Inference API. Wrapped in LangChain's `ChatHuggingFace` to ensure proper instruction formatting.
*   **Search Tool (`DuckDuckGoSearchRun`):** Used to augment the model's responses with live web searching. Best for factual data ("who", "what", "ceo"). Replaced Wikipedia because it guarantees wider, up-to-date internet coverage.
*   **Embeddings & Retriever (Local):** `all-MiniLM-L6-v2` generating embeddings directly on your CPU into a FAISS Vector Database. Useful for chatting over static local company documents or text chunks.

---

## 🧠 Memory Design

We are utilizing LangChain's `ConversationBufferMemory`. 
- **Purpose:** Gives the Chatbot context regarding previous interactions.
- **Mechanism:** It intercepts conversational queries that do *not* require tool intervention. It dynamically unpacks the stored dictionary of arrays as a `history_str` inside `main.py`, pushing it directly into the Llama-3 system prompt.
- **Example Flow:** When a user says "Hello!", it saves `"User: Hello!"` and `"Bot: Hi there!"`. If the user asks "What is my name?" later, the bot reads the `history_str` to remember.

---

## 💬 Sample Chat Log

```text
Initializing bot...
Bot is ready! Type exit to quit.

You: Hi there! Who are you?
Bot: I am a helpful AI assistant. How can I help you today?

You: Who is the CEO of Google?
[Action: Routed to DuckDuckGo Search -> Extracts: Sundar Pichai...]
Bot: The CEO of Google is Sundar Pichai.

You: Tell me about the company OpenAI.
[Action: Routed to FAISS Retriever -> Extracts internal text chunks]
Bot: OpenAI is an AI research and deployment company behind products like ChatGPT.

You: What was the first question I asked you?
[Action: Routed to Memory -> LLM processes chat_history]
Bot: The first question you asked me was "Hi there! Who are you?".
```
