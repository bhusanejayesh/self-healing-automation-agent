import subprocess
from google.adk.tools import tool

@tool
def verify_maven_compile(project_path: str) -> str:
    """
    Runs 'mvn clean compile' in the target project directory to verify syntax correctness.
    """
    try:
        result = subprocess.run(
            ["mvn", "clean", "compile"],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=120
        )
        if result.returncode == 0:
            return "Compilation Successful!"
        else:
            return f"Compilation Failed!\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    except Exception as e:
        return f"Execution failed: {str(e)}"
