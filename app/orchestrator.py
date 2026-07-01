import os
import logging
from pathlib import Path
from app.agents.repository_scanner import repository_scanner_agent
from app.agents.code_analyzer import code_analyzer_agent
from app.agents.runtime_analyzer import runtime_analyzer_agent
from app.agents.root_cause import root_cause_agent
from app.agents.self_healer import self_healer_agent
from app.tools.maven_tools import run_bdd_tests, verify_maven_compile

logger = logging.getLogger(__name__)

class AutomationOrchestrator:
    def __init__(self, repo_path):
        self.repo_path = repo_path
        self.project_context = ""

    def scan_repository(self):
        logger.info(f"Scanning repository at {self.repo_path}")
        # Collect basic file structure to give context to the AI
        files = []
        base = Path(self.repo_path)
        for file_path in base.rglob("*"):
            if file_path.is_file():
                files.append(str(file_path.relative_to(base)))
        
        response = repository_scanner_agent.run(f"Project path: {self.repo_path}. Structure: {files}")
        self.project_context = response.content
        return response

    def run_flakiness_analysis(self):
        print("[*] Starting Flakiness Analysis...")
        # 1. Analyze Code
        code_findings = code_analyzer_agent.run(
            f"Analyze the automation code at: {self.repo_path}. "
            f"Repository context: {self.project_context}. "
            "Use your tools to read the actual code files from this path."
        )
        
        # 2. Analyze Logs
        runtime_findings = runtime_analyzer_agent.run(
            f"Analyze the test execution logs for the project at: {self.repo_path}. "
            f"Repository context: {self.project_context}. "
            "Use your tools to examine logs in the 'target' directory."
        )
        
        # 3. Correlation (Root Cause)
        rca_prompt = f"Code Findings: {code_findings.content}\nRuntime Evidence: {runtime_findings.content}"
        rca_result = root_cause_agent.run(rca_prompt)
        
        return rca_result.content

    def run_self_healing_cycle(self):
        print("[*] Running tests and checking for failures...")
        test_results = run_bdd_tests(self.repo_path)
        
        if "passed" in test_results.lower():
            return "Tests passed. No healing required."

        print("[!] Failure detected. Identifying fix...")
        # Analyze why it failed (simplified for this turn)
        rca = self.run_flakiness_analysis()
        
        # Generate fix
        fix_response = self_healer_agent.run(f"Apply fix for this Root Cause: {rca}. Project: {self.repo_path}")
        
        # Validate syntax
        print("[*] Validating fix via compilation...")
        compilation = verify_maven_compile(self.repo_path)
        
        if "Successful" in compilation:
            # Re-run tests to confirm stability
            print("[*] Fix applied. Re-running tests...")
            final_results = run_bdd_tests(self.repo_path)
            return f"Healing attempt complete.\nValidation: {compilation}\nFinal Test Status: {final_results}"
        else:
            return f"Healing failed during validation.\nError: {compilation}"

    def generate_full_report(self):
        # Placeholder for the Report Generator agent
        print("[*] Generating Flakiness Report...")
        analysis = self.run_flakiness_analysis()
        return f"# Flakiness Report\n\n## Summary\n{analysis}"