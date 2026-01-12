#!/usr/bin/env python3
"""
AETHER: Auto-Approve Function
Automatically approves validated changes

Runs every minute - autonomous approval
"""

import json
import logging
from datetime import datetime

import functions_framework
from google.cloud import firestore, pubsub_v1

logger = logging.getLogger(__name__)

db = firestore.Client()
publisher = pubsub_v1.PublisherClient()

PROJECT_ID = "infinity-x-one-systems"


@functions_framework.http
def auto_approve(request):
    """
    Auto-Approve Function
    Approves changes that have passed validation
    """
    logger.info("👍 AETHER Auto-Approve Started")

    try:
        request_json = request.get_json(silent=True) or {}

        approval_result = {
            "timestamp": datetime.utcnow().isoformat(),
            "action": "auto_approve",
            "approved": False,
            "approval_reason": "",
            "approval_details": {},
        }

        # Get validation status
        request_json.get("validation_id")

        # Check recent validations
        validations = (
            db.collection("aether-validations")
            .where("all_valid", "==", True)
            .order_by("timestamp", direction=firestore.Query.DESCENDING)
            .limit(1)
            .stream()
        )

        for validation in validations:
            validation_data = validation.to_dict()

            # Approval criteria
            criteria = {
                "syntax_valid": False,
                "tests_passed": False,
                "coverage_sufficient": False,
                "type_safe": False,
            }

            # Check each criterion
            for detail in validation_data.get("validation_details", []):
                check = detail.get("check")
                passed = detail.get("passed", False)

                if check == "syntax" and passed:
                    criteria["syntax_valid"] = True
                elif check == "unit_tests" and passed:
                    criteria["tests_passed"] = True
                elif check == "coverage" and passed:
                    criteria["coverage_sufficient"] = True
                elif check == "type_checking" and passed:
                    criteria["type_safe"] = True

            # Approve if all criteria met
            if all(criteria.values()):
                approval_result["approved"] = True
                approval_result["approval_reason"] = "All validation criteria met"
                approval_result["approval_details"] = criteria

                logger.info("✅ APPROVED - All criteria met")

                # Publish to commit trigger
                topic_path = publisher.topic_path(PROJECT_ID, "aether-commit-trigger")
                message_data = json.dumps(
                    {
                        "approval_id": datetime.utcnow().isoformat(),
                        "status": "approved",
                        "validation_id": validation.id,
                    }
                ).encode("utf-8")
                publisher.publish(topic_path, message_data)
                logger.info("✅ Published to commit trigger")
            else:
                approval_result["approval_reason"] = "Not all criteria met"
                approval_result["approval_details"] = criteria
                logger.warning("⚠️  REJECTED - Criteria not met: {criteria}")

        # Store approval result
        db.collection("aether-approvals").add(approval_result)

        logger.info(
            f"✅ Approval decision: {'APPROVED' if approval_result['approved'] else 'REJECTED'}"
        )
        return approval_result, 200

    except Exception as e:
        logger.error("❌ Approval failed: {e}")
        return {"status": "error", "message": str(e)}, 500
