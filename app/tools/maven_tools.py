import subprocess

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

def run_bdd_tests(project_path: str) -> str:
    """
    Runs 'mvn clean test' in the target project directory.
    In case of failure, it retries execution up to 2 times (3 attempts total).
    """
    max_retries = 2
    attempts = 0
    
    while attempts <= max_retries:
        try:
            result = subprocess.run(
                ["mvn", "clean", "test"],
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=600  # Tests typically need more time
            )
            if result.returncode == 0:
                return f"Tests passed on attempt {attempts + 1}. Report generated in target/cucumber-reports."
            
            attempts += 1
            if attempts > max_retries:
                return (f"Tests failed after {attempts} attempts. Report published to target/cucumber-reports.\n"
                        f"Final Error Summary:\n{result.stdout[-1000:]}")
            
        except Exception as e:
            return f"Execution failed: {str(e)}"
            
    return "Test execution workflow completed."
