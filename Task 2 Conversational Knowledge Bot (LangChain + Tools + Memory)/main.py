from retriever import create_retriever
from tools import create_tools
from memory import create_memory

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["HF_TOKEN"] = os.getenv('HUGGINGFACEHUB_API_TOKEN')

def classify_query(query):
    query = query.lower()
    
    if 'who' in query or 'ceo' in query or 'what' in query:
        return 'search'
    elif 'tell me about' in query or 'company' in query:
        return 'retriever'
    else:
        return 'llm'

def main():
    print('Initializing bot...')

    retriever = create_retriever()
    tools = create_tools(retriever)
    memory = create_memory()

    endpoint = HuggingFaceEndpoint(
        repo_id='meta-llama/Meta-Llama-3-8B-Instruct',
        temperature=0.01,
        max_new_tokens=150
    )
    llm = ChatHuggingFace(llm=endpoint)

    print('Bot is ready! Type exit to quit.\n')

    while True:
        query = input('You: ').strip()

        if query.lower() == 'exit':
            print('Exiting...')
            break
            
        if not query:
            print('Please enter a valid query.')
            continue

        query_type = classify_query(query)

        if query_type == 'search':
            try:
                tool_output = tools[0].func(query)
                prompt = f'Answer the user question based on the information below.\n\nQuestion: {query}\n\nInformation:\n{tool_output}\n\nAnswer clearly and concisely:\n'
                response = llm.invoke(prompt).content
            except Exception as e:
                response = 'HuggingFace API Error: ' + str(e)

        elif query_type == 'retriever':
            try:
                tool_output = tools[1].func(query)
                prompt = f'Answer the user question based on the information below.\n\nQuestion: {query}\n\nInformation:\n{tool_output}\n\nAnswer clearly:\n'
                response = llm.invoke(prompt).content
            except Exception as e:
                response = 'HuggingFace API Error: ' + str(e)

        else:
            history_vars = memory.load_memory_variables({})
            history = history_vars.get('chat_history', [])
            
            if isinstance(history, list):
                formatted_history = []
                for msg in history:
                    sender = 'User' if msg.type == 'human' else 'Bot'
                    formatted_history.append(f'{sender}: {msg.content}')
                history_str = '\n'.join(formatted_history)
            else:
                history_str = str(history)
                
            context = f'Conversation history:\n{history_str}\n\nUser: {query}\nAssistant:'
            
            try:
                response = llm.invoke(context).content
            except Exception as e:
                response = 'HuggingFace API Error: ' + str(e)

        memory.chat_memory.add_user_message(query)
        memory.chat_memory.add_ai_message(response)
        
        print('Bot:', response)

if __name__ == '__main__':
    main()

