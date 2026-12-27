import os
import time

from dotenv import load_dotenv
from google import genai

from tools.codebase_explorer import (
    list_python_files,
    read_python_file,
)

from tools.bug_detector import detect_bugs

from tools.test_generator import (
    generate_tests,
    run_tests,
)

from tools.code_fixer import CodeFixer

from tools.code_reviewer import (
    save_suggested_code,
)

from tools.code_impact_analyzer import (
    analyze_change_impact,
)

from tools.code_quality_analyzer import (
    analyze_code_quality,
)


load_dotenv()


class SoftwareDeveloperAgent:

    def __init__(self):

        self.project_path = "workspace"

        self.code_fixer = CodeFixer()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. "
                "Please check your .env file."
            )

        self.client = genai.Client(
            api_key=api_key
        )

        self.model_name = "gemini-3.5-flash-lite"

    # -----------------------------------------
    # STEP 1: Explore Project Files
    # -----------------------------------------
    def explore_project(self):

        print("\n[Agent] Exploring project files...")

        files = list_python_files(
            self.project_path
        )

        source_code = ""

        for file_name in files:

            print(f"[Agent] Reading: {file_name}")

            content = read_python_file(
                self.project_path,
                file_name
            )

            source_code += (
                f"\n\nFILE: {file_name}\n"
                f"{content}"
            )

        return files, source_code

    # -----------------------------------------
    # STEP 2: Bug Detection
    # -----------------------------------------
    def run_bug_detection(self):

        print("\n[Agent] Running Smart Bug Detector...")

        try:

            bug_report = detect_bugs(
                self.project_path
            )

        except Exception as error:

            bug_report = (
                "Bug detection failed.\n"
                f"Reason: {error}"
            )

        print(bug_report)

        return bug_report

    # -----------------------------------------
    # STEP 3: Test Generation
    # -----------------------------------------
    def run_test_generation(self):

        print("\n[Agent] Generating automated tests...")

        try:

            test_generation_report = generate_tests(
                self.project_path,
                "sample.py"
            )

        except Exception as error:

            test_generation_report = (
                "Test generation failed.\n"
                f"Reason: {error}"
            )

        print(test_generation_report)

        return test_generation_report

    # -----------------------------------------
    # STEP 4: Test Execution
    # -----------------------------------------
    def run_test_execution(self):

        print("\n[Agent] Executing automated tests...")

        try:

            test_execution_report = run_tests(
                self.project_path
            )

        except Exception as error:

            test_execution_report = (
                "Test execution failed.\n"
                f"Reason: {error}"
            )

        print(test_execution_report)

        return test_execution_report

    # -----------------------------------------
    # STEP 5: Change Impact Analysis
    # -----------------------------------------
    def run_impact_analysis(self):

        print("\n[Agent] Running Change Impact Analyzer...")

        impact_reports = []

        target_functions = [
            "divide",
            "calculate_average",
        ]

        for function_name in target_functions:

            try:

                impact_report = analyze_change_impact(
                    self.project_path,
                    function_name
                )

            except Exception as error:

                impact_report = (
                    f"Impact analysis failed for "
                    f"{function_name}.\n"
                    f"Reason: {error}"
                )

            impact_reports.append(
                impact_report
            )

            print(impact_report)

        return "\n\n".join(impact_reports)

    # -----------------------------------------
    # STEP 6: Code Quality Analysis
    # -----------------------------------------
    def run_quality_analysis(self):

        print("\n[Agent] Running Code Quality Analyzer...")

        try:

            quality_report = analyze_code_quality(
                self.project_path
            )

        except Exception as error:

            quality_report = (
                "Code quality analysis failed.\n"
                f"Reason: {error}"
            )

        print(quality_report)

        return quality_report

    # -----------------------------------------
    # STEP 7: AI Code Fix Suggestion
    # -----------------------------------------
    def generate_code_fix(
        self,
        source_code,
        bug_report
    ):

        print("\n[Agent] Requesting AI code suggestions...")

        try:

            fix_report = self.code_fixer.suggest_fix(
                source_code,
                bug_report
            )

        except Exception as error:

            fix_report = (
                "[AI_FIX_FAILED] "
                f"Code suggestion failed: {error}"
            )

        print("\n===== AI CODE FIX SUGGESTION =====")

        print(fix_report)

        return fix_report

    # -----------------------------------------
    # STEP 8: Save Suggested Code
    # -----------------------------------------
    def save_code_suggestion(self, fix_report):

        print("\n[Agent] Saving suggested code for review...")

        if not fix_report:

            save_report = (
                "Suggested code was not saved. "
                "No code suggestion was returned."
            )

        elif fix_report.startswith("[AI_FIX_FAILED]"):

            save_report = (
                "Suggested code was not saved.\n"
                "Reason: " + fix_report
            )

        else:

            try:

                save_report = save_suggested_code(
                    self.project_path,
                    "sample.py",
                    fix_report
                )

            except Exception as error:

                save_report = (
                    "Saving suggested code failed.\n"
                    f"Reason: {error}"
                )

        print(save_report)

        return save_report

    # -----------------------------------------
    # STEP 9A: Local Professional Report
    # -----------------------------------------
    def generate_local_report(
        self,
        task,
        files,
        bug_report,
        test_generation_report,
        test_execution_report,
        impact_report,
        quality_report,
        fix_report,
        save_report
    ):

        file_list = (
            "\n".join(f"- {file}" for file in files)
            if files
            else "No Python files found."
        )

        final_report = f"""
================================================
       AI SOFTWARE DEVELOPER AGENT REPORT
================================================

1. EXECUTIVE SUMMARY

Project analysis was completed using local
software analysis modules.

The Gemini professional report service was
unavailable. This report was generated locally.

2. USER TASK

{task}

3. PROJECT OVERVIEW

Python files analyzed: {len(files)}

Files:
{file_list}

4. BUG DETECTION RESULTS

{bug_report}

5. TEST GENERATION RESULTS

{test_generation_report}

6. TEST EXECUTION RESULTS

{test_execution_report}

7. CHANGE IMPACT ANALYSIS

{impact_report}

8. CODE QUALITY ASSESSMENT

{quality_report}

9. AI CODE SUGGESTION

{fix_report}

10. CODE MODIFICATION STATUS

{save_report}

11. RISK ASSESSMENT

- Static analysis cannot identify every possible bug.
- Passing tests do not guarantee complete correctness.
- Suggested code should be reviewed before approval.
- Backups should be retained before code modifications.
- Dependencies and security should be checked separately.

12. RECOMMENDED NEXT STEPS

- Review suggested code.
- Verify all automated tests.
- Add edge-case test cases.
- Review code dependencies.
- Check application security.
- Maintain backups before future modifications.

================================================
                 END OF REPORT
================================================
"""

        return final_report

    # -----------------------------------------
    # STEP 9B: Professional AI Report
    # -----------------------------------------
    def generate_professional_report(
        self,
        task,
        files,
        source_code,
        bug_report,
        test_generation_report,
        test_execution_report,
        impact_report,
        quality_report,
        fix_report,
        save_report
    ):

        print("\n[Agent] Generating professional AI report...")

        prompt = f"""
You are a senior software engineering analyst.

Prepare a professional software development report.

USER TASK:
{task}

PROJECT FILES:
{files}

SOURCE CODE:
{source_code}

BUG DETECTION:
{bug_report}

TEST GENERATION:
{test_generation_report}

TEST EXECUTION:
{test_execution_report}

CHANGE IMPACT:
{impact_report}

CODE QUALITY:
{quality_report}

AI CODE SUGGESTION:
{fix_report}

CODE SAVE STATUS:
{save_report}

Include:

1. Executive Summary
2. Project Overview
3. Bug Detection Results
4. Automated Testing Results
5. Change Impact Analysis
6. Code Quality Assessment
7. AI Suggested Improvements
8. Code Modification Status
9. Risk Assessment
10. Recommended Next Steps

Rules:
- Do not invent test results.
- Do not claim a suggested fix was applied unless confirmed.
- Mention any failed analysis stages.
- Use professional language.
"""

        for attempt in range(3):

            try:

                response = self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt
                )

                if response.text and response.text.strip():

                    return response.text

                print(
                    "[Agent] Gemini returned an empty report."
                )

            except Exception as error:

                print(
                    f"[Agent] Report attempt "
                    f"{attempt + 1} failed: {error}"
                )

            if attempt < 2:

                time.sleep(3 * (attempt + 1))

        print(
            "[Agent] Gemini unavailable. "
            "Generating local report..."
        )

        return self.generate_local_report(
            task,
            files,
            bug_report,
            test_generation_report,
            test_execution_report,
            impact_report,
            quality_report,
            fix_report,
            save_report
        )

    # -----------------------------------------
    # MAIN CODEBASE ANALYSIS
    # -----------------------------------------
    def analyze_codebase(self, task):

        print("\n===== AI SOFTWARE DEVELOPER AGENT =====")

        # STEP 1
        files, source_code = self.explore_project()

        if not files:

            return {
                "error": "No Python files found in workspace.",
                "exploration": [],
            }

        # STEP 2
        bug_report = self.run_bug_detection()

        # STEP 3
        test_generation_report = self.run_test_generation()

        # STEP 4
        test_execution_report = self.run_test_execution()

        # STEP 5
        impact_report = self.run_impact_analysis()

        # STEP 6
        quality_report = self.run_quality_analysis()

        # STEP 7
        fix_report = self.generate_code_fix(
            source_code,
            bug_report
        )

        # STEP 8
        save_report = self.save_code_suggestion(
            fix_report
        )

        # STEP 9
        final_report = self.generate_professional_report(
            task,
            files,
            source_code,
            bug_report,
            test_generation_report,
            test_execution_report,
            impact_report,
            quality_report,
            fix_report,
            save_report
        )

        # -------------------------------------
        # FINAL REPORT
        # -------------------------------------
        print("\n========================================")
        print(" AI SOFTWARE DEVELOPER AGENT FINAL REPORT")
        print("========================================")

        print(final_report)

        # -------------------------------------
        # RETURN ALL REPORTS TO STREAMLIT
        # -------------------------------------
        return {
            "exploration": files,
            "bug_report": bug_report,
            "test_generation": test_generation_report,
            "test_execution": test_execution_report,
            "impact_analysis": impact_report,
            "quality_analysis": quality_report,
            "fix_suggestion": fix_report,
            "save_report": save_report,
            "final_report": final_report,
        }

    # -----------------------------------------
    # RUN AGENT
    # -----------------------------------------
    def run(self, task):

        return self.analyze_codebase(task)