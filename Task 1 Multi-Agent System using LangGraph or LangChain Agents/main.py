from orchestrator import run_system
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def main():
    print("========================================")
    print(" Company Intelligence System (LangChain)")
    print("========================================\n")

    while True:
        company = input("Enter company name or ask a follow-up question (or 'exit'): ")

        if company.lower() == "exit":
            print("Exiting...")
            break

        if not company.strip():
            continue

        try:
            result = run_system(company)
            print("\n--- Analysis & Insights ---\n")
            print(result)
            print("\n---------------------------\n")
        except Exception as e:
            print(f"\n[!] An error occurred: {e}\n")

if __name__ == "__main__":
    main()
