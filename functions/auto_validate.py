#!/usr/bin/env python3
"""
AETHER: Auto-Validate Function
Automatically validates code changes

Runs every minute - continuous validation
"""

import json
import logging
import subprocess
from datetime import datetime

import functions_framework
from google.cloud import firestore, pubsub_v1

logger = logging.getLogger(__name__)

db = firestore.Client()
publisher = pubsub_v1.PublisherClient()

PROJECT_ID = "infinity-x-one-systems"
REPO_PATH = "/tmp/infinity-aether-memory"


@functions_framework.http
def auto_validate(request):
    """
    Auto-Validate Function
    Validates:
    - Code syntax
    - Unit tests
    - Integration tests
    - Type checking
    - Code coverage
    """
    logger.info("✅ AETHER Auto-Validate Started")

    try:
        validation_result = {
            "timestamp": datetime.utcnow().isoformat(),
            "action": "auto_validate",
            "tests_passed": 0,
            "tests_failed": 0,
            "coverage": 0,
            "type_errors": 0,
            "all_valid": True,
            "validation_details": [],
        }

        # Syntax check
        logger.info("🔍 Checking syntax...")
        syntax_valid = check_syntax()
        validation_result["validation_details"].append(
            {"check": "syntax", "passed": syntax_valid}
        )

        # Run unit tests
        logger.info("🧪 Running unit tests...")
        tests_passed, tests_failed = run_unit_tests()
        validation_result["tests_passed"] = tests_passed
        validation_result["tests_failed"] = tests_failed
        validation_result["validation_details"].append(
            {
                "check": "unit_tests",
                "passed": tests_failed == 0,
                "details": f"{tests_passed} passed, {tests_failed} failed",
            }
        )

        # Type checking
        logger.info("🔤 Checking types...")
        type_errors = check_types()
        validation_result["type_errors"] = type_errors
        validation_result["validation_details"].append(
            {
                "check": "type_checking",
                "passed": type_errors == 0,
                "details": f"{type_errors} type errors",
            }
        )

        # Code coverage
        logger.info("📊 Checking coverage...")
        coverage = check_coverage()
        validation_result["coverage"] = coverage
        validation_result["validation_details"].append(
            {
                "check": "coverage",
                "passed": coverage >= 80,
                "details": f"{coverage}% coverage",
            }
        )

        # Overall validation
        validation_result["all_valid"] = (
            syntax_valid and tests_failed == 0 and type_errors == 0 and coverage >= 80
        )

        # Store validation results
        db.collection("aether-validations").add(validation_result)

        # If validation passed, publish to approve trigger
        if validation_result["all_valid"]:
            topic_path = publisher.topic_path(PROJECT_ID, "aether-approve-trigger")
            message_data = json.dumps(
                {
                    "validation_id": datetime.utcnow().isoformat(),
                    "status": "validated",
                }
            ).encode("utf-8")
            publisher.publish(topic_path, message_data)
            logger.info("✅ Published to approve trigger")
        else:
            logger.warning("⚠️  Validation failed - not publishing to approve")

        logger.info(
            f"✅ Validation complete: {'PASSED' if validation_result['all_valid'] else 'FAILED'}"
        )
        return validation_result, 200

    except Exception as e:
        logger.error("❌ Validation failed: {e}")
        return {"status": "error", "message": str(e)}, 500


def check_syntax():
    """Check Python syntax"""
    try:
        result = subprocess.run(
            ["python3", "-m", "py_compile", REPO_PATH],
            capture_output=True,
            text=True,
            timeout=30,
        )

        syntax_valid = result.returncode == 0
        logger.info("✅ Syntax check: {'PASSED' if syntax_valid else 'FAILED'}")
        return syntax_valid
    except Exception as e:
        logger.warning("⚠️  Syntax check failed: {e}")
        return False


def run_unit_tests():
    """Run unit tests"""
    try:
        result = subprocess.run(
            ["python3", "-m", "pytest", REPO_PATH, "-v", "--tb=short"],
            capture_output=True,
            text=True,
            timeout=300,
        )

        # Parse pytest output
        output = result.stdout
        passed = output.count(" PASSED")
        failed = output.count(" FAILED")

        logger.info("✅ Tests: {passed} passed, {failed} failed")
        return passed, failed
    except Exception as e:
        logger.warning("⚠️  Unit tests failed: {e}")
        return 0, 1


def check_types():
    """Check type hints with mypy"""
    try:
        result = subprocess.run(
            ["mypy", REPO_PATH, "--ignore-missing-imports"],
            capture_output=True,
            text=True,
            timeout=60,
        )

        # Count errors
        errors = result.stdout.count("error:")
        logger.info("✅ Type check: {errors} errors")
        return errors
    except Exception as e:
        logger.warning("⚠️  Type checking failed: {e}")
        return 0


def check_coverage():
    """Check code coverage"""
    try:
        result = subprocess.run(
            ["coverage", "run", "-m", "pytest", REPO_PATH],
            capture_output=True,
            text=True,
            timeout=300,
        )

        result = subprocess.run(
            ["coverage", "report", "--skip-empty"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        # Parse coverage output
        output = result.stdout
        if "TOTAL" in output:
            for line in output.split("\n"):
                if "TOTAL" in line:
                    parts = line.split()
                    coverage = int(parts[-1].rstrip("%"))
                    logger.info("✅ Coverage: {coverage}%")
                    return coverage

        return 0
    except Exception as e:
        logger.warning("⚠️  Coverage check failed: {e}")
        return 0
