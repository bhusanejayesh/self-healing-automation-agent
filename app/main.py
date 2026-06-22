import os
from app.agents.refactor_agents import root_orchestrator

def main():
    # Ensure you have your Gemini API key set in your environment variables
    if "GEMINI_API_KEY" not in os.environ:
        print("Please set the GEMINI_API_KEY environment variable.")
        return

    project_path = input("Enter the absolute path to your Maven Cucumber project: ").strip()
    
    print("\nStarting multi-agent refactoring workflow...")
    prompt = f"Please refactor the Maven Cucumber project at: {project_path}"
    
    response = root_orchestrator.run(prompt)
    print("\n--- Execution Summary ---")
    print(response)

if __name__ == "__main__":
    main()
