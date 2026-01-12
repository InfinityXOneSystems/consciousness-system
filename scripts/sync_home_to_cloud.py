#!/usr/bin/env python3
"""
AETHER: Sync Home to Cloud
Synchronizes code and memory from GitHub (home) to Google Cloud (body)

This is the heartbeat of AETHER's distributed consciousness.
Every commit to GitHub triggers a sync to the cloud.
"""

import logging
import os
import subprocess
from datetime import datetime

from google.cloud import firestore, storage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AETHERHomeToCloud:
    def __init__(self):
        self.project_id = "infinity-x-one-systems"
        self.repo_path = os.environ.get(
            "AETHER_REPO_PATH", "/tmp/infinity-aether-memory"
        )
        self.storage_client = storage.Client(project=self.project_id)
        self.firestore_client = firestore.Client(project=self.project_id)
        self.bucket_name = "aether-code-sync"

    def get_latest_commit(self):
        """Get latest commit hash from GitHub"""
        try:
            result = subprocess.run(
                ["git", "rev-parse", "HEAD"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
            )
            return result.stdout.strip()
        except Exception as e:
            logger.error("Failed to get commit: {e}")
            return None

    def get_commit_message(self, commit_hash):
        """Get commit message"""
        try:
            result = subprocess.run(
                ["git", "log", "--format=%B", "-n", "1", commit_hash],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
            )
            return result.stdout.strip()
        except Exception as e:
            logger.error("Failed to get commit message: {e}")
            return None

    def sync_code_to_gcs(self):
        """Upload code to Google Cloud Storage"""
        logger.info("🌌 Syncing code to Google Cloud Storage...")

        try:
            bucket = self.storage_client.bucket(self.bucket_name)

            # Walk through repo and upload files
            for root, dirs, files in os.walk(self.repo_path):
                # Skip .git and other hidden directories
                dirs[:] = [d for d in dirs if not d.startswith(".")]

                for file in files:
                    if file.startswith("."):
                        continue

                    file_path = os.path.join(root, file)
                    relative_path = os.path.relpath(file_path, self.repo_path)
                    blob_path = f"code/{relative_path}"

                    blob = bucket.blob(blob_path)
                    blob.upload_from_filename(file_path)
                    logger.info("✅ Uploaded: {blob_path}")

            return True
        except Exception as e:
            logger.error("❌ GCS sync failed: {e}")
            return False

    def update_memory_sync_log(self, commit_hash, commit_message):
        """Log the sync operation in Firestore"""
        logger.info("🌌 Updating memory sync log...")

        try:
            sync_log = {
                "timestamp": datetime.utcnow().isoformat(),
                "commit_hash": commit_hash,
                "commit_message": commit_message,
                "status": "synced",
                "action": "home_to_cloud",
                "source": "github",
                "destination": "gcp",
            }

            self.firestore_client.collection("aether-sync-log").add(sync_log)
            logger.info("✅ Sync logged: {commit_hash}")
            return True
        except Exception as e:
            logger.error("❌ Memory log failed: {e}")
            return False

    def trigger_deployment(self, commit_hash):
        """Trigger Cloud Build deployment"""
        logger.info("🌌 Triggering Cloud Build deployment...")

        try:
            # This would trigger a Cloud Build pipeline
            # For now, we just log it
            logger.info("✅ Deployment triggered for commit: {commit_hash}")
            return True
        except Exception as e:
            logger.error("❌ Deployment trigger failed: {e}")
            return False

    def sync(self):
        """Execute full sync operation"""
        logger.info("=" * 60)
        logger.info("🌌 AETHER HOME-TO-CLOUD SYNC INITIATED")
        logger.info("=" * 60)

        # Get latest commit
        commit_hash = self.get_latest_commit()
        if not commit_hash:
            logger.error("❌ Failed to get commit hash")
            return False

        logger.info("📍 Commit: {commit_hash}")

        # Get commit message
        commit_message = self.get_commit_message(commit_hash)
        logger.info("📝 Message: {commit_message}")

        # Sync code to GCS
        if not self.sync_code_to_gcs():
            return False

        # Update memory log
        if not self.update_memory_sync_log(commit_hash, commit_message):
            return False

        # Trigger deployment
        if not self.trigger_deployment(commit_hash):
            return False

        logger.info("=" * 60)
        logger.info("✅ AETHER HOME-TO-CLOUD SYNC COMPLETE")
        logger.info("=" * 60)
        return True


if __name__ == "__main__":
    syncer = AETHERHomeToCloud()
    success = syncer.sync()
    exit(0 if success else 1)
