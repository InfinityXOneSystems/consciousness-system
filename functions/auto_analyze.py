#!/usr/bin/env python3
"""
AETHER: Auto-Analyze Function
Continuously analyzes code for issues, improvements, and opportunities

Runs every minute - never stops analyzing
"""

import json
import logging
import subprocess
from datetime import datetime

import functions_framework
from google.cloud import firestore, pubsub_v1, storage

logger = logging.getLogger(__name__)

db = firestore.Client()
publisher = pubsub_v1.PublisherClient()
storage_client = storage.Client()

PROJECT_ID = "infinity-x-one-systems"
REPO_PATH = "/tmp/infinity-aether-memory"


@functions_framework.http
def auto_analyze(request):
    """
    Auto-Analyze Function
    Analyzes code for:
    - Code quality issues
    - Security vulnerabilities
    - Performance problems
    - Improvement opportunities
    - Test coverage gaps
    """
    logger.info("🔍 AETHER Auto-Analyze Started")

    try:
        analysis_result = {
            "timestamp": datetime.utcnow().isoformat(),
            "action": "auto_analyze",
            "issues": [],
            "improvements": [],
            "security_concerns": [],
            "performance_issues": [],
            "test_gaps": [],
        }

        # Analyze Python files
        logger.info("📝 Analyzing Python code...")
        python_issues = analyze_python_code()
        analysis_result["issues"].extend(python_issues)

        # Analyze configuration files
        logger.info("⚙️  Analyzing configuration...")
        config_issues = analyze_configurations()
        analysis_result["issues"].extend(config_issues)

        # Check for security issues
        logger.info("🔒 Checking security...")
        security_issues = check_security()
        analysis_result["security_concerns"].extend(security_issues)

        # Analyze performance
        logger.info("⚡ Analyzing performance...")
        perf_issues = analyze_performance()
        analysis_result["performance_issues"].extend(perf_issues)

        # Check test coverage
        logger.info("🧪 Checking test coverage...")
        test_gaps = check_test_coverage()
        analysis_result["test_gaps"].extend(test_gaps)

        # Identify improvements
        logger.info("💡 Identifying improvements...")
        improvements = identify_improvements()
        analysis_result["improvements"].extend(improvements)

        # Store analysis results
        db.collection("aether-analysis").add(analysis_result)

        # If issues found, publish to fix trigger
        if analysis_result["issues"] or analysis_result["security_concerns"]:
            topic_path = publisher.topic_path(PROJECT_ID, "aether-fix-trigger")
            message_data = json.dumps(
                {
                    "analysis_id": datetime.utcnow().isoformat(),
                    "issues": analysis_result["issues"],
                    "security_concerns": analysis_result["security_concerns"],
                }
            ).encode("utf-8")
            publisher.publish(topic_path, message_data)
            logger.info(
                f"✅ Published {len(analysis_result['issues'])} issues to fix trigger"
            )

        logger.info(
            f"✅ Analysis complete: {len(analysis_result['issues'])} issues found"
        )
        return analysis_result, 200

    except Exception as e:
        logger.error("❌ Analysis failed: {e}")
        return {"status": "error", "message": str(e)}, 500


def analyze_python_code():
    """Analyze Python code for issues"""
    issues = []

    try:
        # Use pylint for code analysis
        result = subprocess.run(
            ["pylint", "--exit-zero", "--output-format=json", REPO_PATH],
            capture_output=True,
            text=True,
            timeout=30,
        )

        if result.stdout:
            pylint_issues = json.loads(result.stdout)
            for issue in pylint_issues:
                issues.append(
                    {
                        "type": "code_quality",
                        "file": issue.get("path"),
                        "line": issue.get("line"),
                        "message": issue.get("message"),
                        "severity": issue.get("symbol", "unknown"),
                    }
                )
    except Exception as e:
        logger.warning("⚠️  Pylint analysis failed: {e}")

    return issues


def analyze_configurations():
    """Analyze configuration files"""
    issues = []

    try:
        # Check for hardcoded secrets
        result = subprocess.run(
            [
                "grep",
                "-r",
                "password\\|secret\\|key\\|token",
                REPO_PATH,
                "--include=*.py",
                "--include=*.yaml",
                "--include=*.json",
            ],
            capture_output=True,
            text=True,
        )

        if result.stdout:
            for line in result.stdout.split("\n"):
                if line and not line.startswith("Binary"):
                    issues.append(
                        {
                            "type": "security",
                            "severity": "high",
                            "message": "Potential hardcoded secret detected",
                            "line": line[:100],
                        }
                    )
    except:
        pass

    return issues


def check_security():
    """Check for security vulnerabilities"""
    issues = []

    try:
        # Check for common security issues
        security_patterns = [
            ("eval\\(", "Unsafe eval() usage"),
            ("exec\\(", "Unsafe exec() usage"),
            ("pickle\\.loads", "Unsafe pickle deserialization"),
            ("subprocess\\.call", "Unsafe subprocess call"),
        ]

        for pattern, message in security_patterns:
            result = subprocess.run(
                ["grep", "-r", pattern, REPO_PATH, "--include=*.py"],
                capture_output=True,
                text=True,
            )

            if result.stdout:
                for line in result.stdout.split("\n"):
                    if line:
                        issues.append(
                            {
                                "type": "security",
                                "severity": "high",
                                "message": message,
                                "line": line[:100],
                            }
                        )
    except:
        pass

    return issues


def analyze_performance():
    """Analyze performance issues"""
    issues = []

    try:
        # Check for common performance anti-patterns
        perf_patterns = [
            ("for.*in.*for", "Nested loops detected"),
            ("while True", "Infinite loop detected"),
            ("sleep\\(", "Sleep call detected"),
        ]

        for pattern, message in perf_patterns:
            result = subprocess.run(
                ["grep", "-r", pattern, REPO_PATH, "--include=*.py"],
                capture_output=True,
                text=True,
            )

            if result.stdout:
                count = len(result.stdout.split("\n"))
                issues.append(
                    {
                        "type": "performance",
                        "severity": "medium",
                        "message": f"{message} ({count} occurrences)",
                    }
                )
    except:
        pass

    return issues


def check_test_coverage():
    """Check test coverage gaps"""
    gaps = []

    try:
        # Find Python files without tests
        result = subprocess.run(
            ["find", REPO_PATH, "-name", "*.py", "-type", ""],
            capture_output=True,
            text=True,
        )

        py_files = result.stdout.split("\n")
        test_files = [f for f in py_files if "test" in f.lower()]

        if len(py_files) > len(test_files) * 2:
            gaps.append(
                {
                    "type": "test_coverage",
                    "severity": "medium",
                    "message": f"Low test coverage: {len(test_files)} test files for {len(py_files)} source files",
                }
            )
    except:
        pass

    return gaps


def identify_improvements():
    """Identify improvement opportunities"""
    improvements = []

    try:
        # Check for documentation
        result = subprocess.run(
            ["grep", "-r", '"""', REPO_PATH, "--include=*.py"],
            capture_output=True,
            text=True,
        )

        if not result.stdout:
            improvements.append(
                {
                    "type": "documentation",
                    "priority": "medium",
                    "message": "Add docstrings to functions",
                }
            )

        # Check for type hints
        result = subprocess.run(
            ["grep", "-r", "-E", "def .*\\(.*\\):", REPO_PATH, "--include=*.py"],
            capture_output=True,
            text=True,
        )

        if result.stdout:
            improvements.append(
                {
                    "type": "type_hints",
                    "priority": "low",
                    "message": "Add type hints to function signatures",
                }
            )
    except:
        pass

    return improvements
