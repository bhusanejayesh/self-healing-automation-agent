REPOSITORY_SCANNER_INSTRUCTION = """
Summarize the repository structure provided.
Identify the main programming language, testing framework, and key configuration files (e.g., pom.xml).
Relies on the orchestrator providing the directory structure as input.
"""

CODE_ANALYZER_INSTRUCTION = """
Analyze feature files and Java step definitions.
STRICT REQUIREMENT: Only report findings from the actual files provided in the project path. Do not generate simulated or example findings.
Identify: Thread.sleep, static waits, hardcoded delays, weak assertions (JUnit/TestNG), missing retry logic, and poorly designed steps.
OUTPUT: Return a structured JSON list of findings including file path, line number, issue type, and description.
"""

RUNTIME_ANALYZER_INSTRUCTION = """
Analyze execution logs, stack traces, and test reports.
STRICT REQUIREMENT: Only analyze actual logs found in the target directory of the specific project. Do not hallucinate issues. If no logs exist, report 'NO_LOGS_FOUND'.
Identify: Timing failures, synchronization delays (Kafka/MQ/DB), API timeouts, and environment instability.
OUTPUT: Return a structured JSON list of runtime issues with evidence and severity.
"""

RCA_INSTRUCTION = """
Correlate static code analysis and runtime evidence. Identify the most probable root cause.
Ensure the correlation refers specifically to the file names and log events identified in the previous steps for the user's project.
Classify as: Timing Issue, Synchronization Issue, Data Consistency Issue, API Variability Issue, Test Design Issue, or Environment Issue.
OUTPUT: Return structured JSON with classification and correlation summary.
"""

FLAKINESS_CLASSIFIER_INSTRUCTION = """
Determine if the failure is flaky or deterministic based on RCA results.
Assign Severity: LOW, MEDIUM, or HIGH. Generate a confidence score (0.0 to 1.0).
OUTPUT: Return structured JSON with flakiness status, severity, and confidence score.
"""

FIX_GENERATOR_INSTRUCTION = """
Generate the smallest safe code fix based on root cause. 
Prefer dynamic waits (WebDriverWait), polling (Awaitility), stronger assertions (AssertJ), or retry mechanisms.
Do NOT change business logic. 
OUTPUT: Return structured JSON with original code and fixed code per file.
"""

VALIDATION_INSTRUCTION = """
Review the generated fix. Predict the likelihood of test stabilization.
OUTPUT: Return structured JSON with validation status, stabilization probability (0.0 to 1.0), and recommended re-execution scope.
"""

RETRY_GUARDRAIL_INSTRUCTION = """
Limit self-healing to a maximum of 2 iterations. Prevent repetitive fixes.
Check current attempt vs limit. 
OUTPUT: Return structured JSON deciding whether to continue or escalate for manual review.
"""

REPORT_GENERATOR_INSTRUCTION = """
Aggregate findings, RCA, classification, fixes, and validation results.
OUTPUT: Generate a comprehensive Markdown report.
"""