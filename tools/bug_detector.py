import os
import re
import ast
import json
from datetime import datetime

from google import genai


# ==========================================
# CONFIGURATION
# ==========================================

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


# ==========================================
# PYTHON STATIC ANALYSIS
# ==========================================

def static_python_analysis(code):

    issues = []

    try:
        tree = ast.parse(code)

    except SyntaxError as error:

        issues.append({
            "type": "Syntax Error",
            "severity": "High",
            "line": error.lineno,
            "description": error.msg
        })

        return {
            "syntax_valid": False,
            "issues": issues,
            "functions": 0,
            "classes": 0,
            "lines": len(code.splitlines())
        }

    for node in ast.walk(tree):

        if isinstance(node, ast.Call):

            if isinstance(node.func, ast.Name):

                if node.func.id in ["eval", "exec"]:

                    issues.append({
                        "type": "Security Warning",
                        "severity": "High",
                        "line": node.lineno,
                        "description": (
                            f"Risky function detected: {node.func.id}"
                        )
                    })

    return {
        "syntax_valid": True,
        "issues": issues,
        "functions": sum(
            isinstance(node, ast.FunctionDef)
            for node in ast.walk(tree)
        ),
        "classes": sum(
            isinstance(node, ast.ClassDef)
            for node in ast.walk(tree)
        ),
        "lines": len(code.splitlines())
    }


# ==========================================
# EXTRACT JSON
# ==========================================

def extract_json(text):

    cleaned = text.strip()

    cleaned = re.sub(r"^```json\s*", "", cleaned)
    cleaned = re.sub(r"^```\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        return json.loads(cleaned)

    except json.JSONDecodeError:

        match = re.search(
            r"\{.*\}",
            cleaned,
            re.DOTALL
        )

        if match:
            return json.loads(match.group(0))

        raise ValueError("Gemini returned invalid JSON.")


# ==========================================
# GEMINI ANALYSIS
# ==========================================

def gemini_code_analysis(code, language, api_key):

    if not api_key:
        raise ValueError("Gemini API key not found.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an expert software debugging assistant.

Analyze the following {language} code.

Identify:
1. Syntax errors
2. Logical errors
3. Runtime errors
4. Security vulnerabilities
5. Code quality problems
6. Improvements
7. Test cases

Return ONLY valid JSON in this format:

{{
    "summary": "Analysis summary",
    "overall_status": "Good / Needs Improvement / Critical Issues",
    "quality_score": 0,
    "bugs": [
        {{
            "title": "Bug title",
            "severity": "High / Medium / Low",
            "line": 1,
            "description": "Bug explanation",
            "recommendation": "How to fix"
        }}
    ],
    "security_risks": [
        {{
            "title": "Security issue",
            "severity": "High / Medium / Low",
            "description": "Risk explanation",
            "recommendation": "Solution"
        }}
    ],
    "improvements": [],
    "test_cases": [],
    "fixed_code": "Complete corrected code"
}}

Rules:
- Analyze only the selected programming language.
- Do not invent bugs.
- Preserve the original program functionality.
- Return complete corrected code.
- If no bugs exist, return an empty bugs list.
- Quality score must be between 0 and 100.

Programming Language: {language}

CODE:

{code}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return extract_json(response.text)


# ==========================================
# MAIN ANALYZE FUNCTION
# ==========================================

def analyze_code(code, language, api_key=None):

    if not code.strip():
        raise ValueError("Please enter code.")

    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("Gemini API key not found.")

    static_result = None

    if language.lower() == "python":

        static_result = static_python_analysis(code)

    ai_result = gemini_code_analysis(
        code,
        language,
        api_key
    )

    return {
        "language": language,
        "created_at": datetime.now().strftime(
            "%d %b %Y, %I:%M %p"
        ),
        "original_code": code,
        "static_analysis": static_result,
        "ai_analysis": ai_result
    }


# ==========================================
# PROJECT BUG DETECTOR
# ==========================================

def detect_bugs(project_path):

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        return "Gemini API key not found."

    reports = []

    ignored_dirs = {
        "__pycache__",
        ".pytest_cache",
        ".venv",
        "venv",
        "node_modules",
        ".git"
    }

    for root, dirs, files in os.walk(project_path):

        dirs[:] = [
            folder for folder in dirs
            if folder not in ignored_dirs
        ]

        for filename in files:

            if not filename.endswith(".py"):
                continue

            file_path = os.path.join(root, filename)

            try:

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    code = file.read()

                if not code.strip():
                    continue

                result = analyze_code(
                    code,
                    "Python",
                    api_key
                )

                ai = result.get("ai_analysis", {})

                reports.append(
                    f"\nFILE: {file_path}\n"
                    f"SUMMARY: {ai.get('summary', '')}\n"
                    f"QUALITY: {ai.get('quality_score', 0)}\n"
                    f"BUGS: {ai.get('bugs', [])}\n"
                    f"SECURITY: {ai.get('security_risks', [])}\n"
                )

            except Exception as error:

                reports.append(
                    f"\n{filename}: {error}"
                )

    if not reports:
        return "No Python files found."

    return "\n".join(reports)