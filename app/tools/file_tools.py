import os
import json

def read_bdd_files(project_path: str) -> str:
    """Reads all .feature and StepDefinition.java files from the project path."""
    code_base = {}
    if not os.path.exists(project_path):
        return json.dumps({"error": f"Path {project_path} does not exist."})
        
    for root, _, files in os.walk(project_path):
        for file in files:
            if file.endswith(".feature") or "StepDefinition" in file:
                full_path = os.path.join(root, file)
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        code_base[full_path] = f.read()
                except Exception as e:
                    code_base[full_path] = f"Error: {str(e)}"
    return json.dumps(code_base)

def write_refactored_file(filepath: str, content: str) -> str:
    """
    Writes the refactored code content to the specified file path.
    """
    try:
        # Create directories if they do not exist
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Success: File successfully refactored and saved to {filepath}"
    except Exception as e:
        return f"Error: Failed to write file due to: {str(e)}"
