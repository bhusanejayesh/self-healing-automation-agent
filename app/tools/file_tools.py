from pathlib import Path
import json
import logging

logger = logging.getLogger(__name__)

def read_bdd_files(project_path: str) -> str:
    """
    Reads all .feature and Java Step Definition files from the project path.
    Targets standard Maven structures (src/test/java and src/test/resources).
    """
    code_base = {}
    base_path = Path(project_path)
    
    if not base_path.exists():
        return json.dumps({"error": f"Path {project_path} does not exist."})
        
    # Walk through the project and collect features and java step definitions
    for file_path in base_path.rglob("*"):
        if file_path.is_file():
            # Target .feature files and all .java files (which likely contain step defs/assertions)
            if file_path.suffix == ".feature" or file_path.suffix == ".java":
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        code_base[str(file_path)] = f.read()
                except Exception as e:
                    code_base[str(file_path)] = f"Error reading file: {str(e)}"
                    
    return json.dumps(code_base)

def read_test_logs(project_path: str) -> str:
    """
    Reads execution logs and test reports from the target directory.
    Targets typical Maven/Cucumber output paths.
    """
    logs_base = Path(project_path) / "target"
    log_data = {}
    
    if not logs_base.exists():
        return json.dumps({"error": f"Target directory in {project_path} does not exist."})
        
    # Collect log files
    for log_file in logs_base.rglob("*.log"):
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                log_data[str(log_file)] = f.read()[-10000:] # Capture tail of the log
        except Exception as e:
            log_data[str(log_file)] = f"Error reading log: {str(e)}"
            
    # Collect JSON reports for structured execution analysis
    for report_file in logs_base.rglob("*.json"):
        if "cucumber" in report_file.name.lower():
            try:
                with open(report_file, 'r', encoding='utf-8') as f:
                    log_data[str(report_file)] = f.read()
            except Exception as e:
                log_data[str(report_file)] = f"Error reading report: {str(e)}"
                
    return json.dumps(log_data)

def write_refactored_file(filepath: str, content: str) -> str:
    """
    Writes the refactored code content to the specified file path.
    """
    try:
        target_path = Path(filepath)
        # Create directories if they do not exist
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Success: File successfully refactored and saved to {target_path}"
    except Exception as e:
        return f"Error: Failed to write file due to: {str(e)}"
