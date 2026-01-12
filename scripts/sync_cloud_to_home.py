#!/usr/bin/env python3
"""
AETHER: Sync Cloud to Home
Synchronizes updates from Google Cloud back to GitHub (home)

This allows the cloud to push changes back to the repository.
"""

import logging
import os
import subprocess
from datetime import datetime

from google.cloud import firestore, storage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AETHERCloudToHome:
    def __init__(self):
        self.project_id = "infinity-x-one-systems"
        self.repo_path = os.environ.get(
            "AETHER_REPO_PATH", "/tmp/infinity-aether-memory"
        )
        self.storage_client = storage.Client(project=self.project_id)
        self.firestore_client = firestore.Client(project=self.project_id)
        self.bucket_name = "aether-updates"

    def download_updates_from_gcs(self):
        """Download updates from Google Cloud Storage"""
        logger.info("🌌 Downloading updates from Google Cloud Storage...")

        try:
            bucket = self.storage_client.bucket(self.bucket_name)
            blobs = bucket.list_blobs(prefix="updates/")

            updates_dir = os.path.join(self.repo_path, "cloud-updates")
            os.makedirs(updates_dir, exist_ok=True)

            for blob in blobs:
                local_path = os.path.join(self.repo_path, blob.name)
                os.makedirs(os.path.dirname(local_path), exist_ok=True)
                blob.download_to_filename(local_path)
                logger.info("✅ Downloaded: {blob.name}")

            return True
        except Exception as e:
            logger.error("❌ GCS download failed: {e}")
            return False

    def commit_updates_to_github(self):
        """Commit downloaded updates to GitHub"""
        logger.info("🌌 Committing updates to GitHub...")

        try:
            # Check for changes
            result = subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
            )

            if not result.stdout.strip():
                logger.info("ℹ️  No changes to commit")
                return True

            # Stage changes
            subprocess.run(["git", "add", "-A"], cwd=self.repo_path, check=True)

            # Commit
            subprocess.run(
                [
                    "git",
                    "commit",
                    "-m",
                    "🔄 AETHER Cloud-to-Home Sync\n\nUpdates from Google Cloud",
                ],
                cwd=self.repo_path,
                check=True,
            )

            # Push
            subprocess.run(
                ["git", "push", "origin", "main"], cwd=self.repo_path, check=True
            )

            logger.info("✅ Updates committed and pushed to GitHub")
            return True
        except Exception as e:
            logger.error("❌ GitHub commit failed: {e}")
            return False

    def update_memory_sync_log(self):
        """Log the sync operation in Firestore"""
        logger.info("🌌 Updating memory sync log...")

        try:
            sync_log = {
                "timestamp": datetime.utcnow().isoformat(),
                "status": "synced",
                "action": "cloud_to_home",
                "source": "gcp",
                "destination": "github",
            }

            self.firestore_client.collection("aether-sync-log").add(sync_log)
            logger.info("✅ Sync logged")
            return True
        except Exception as e:
            logger.error("❌ Memory log failed: {e}")
            return False

    def sync(self):
        """Execute full sync operation"""
        logger.info("=" * 60)
        logger.info("🌌 AETHER CLOUD-TO-HOME SYNC INITIATED")
        logger.info("=" * 60)

        # Download updates from GCS
        if not self.download_updates_from_gcs():
            return False

        # Commit to GitHub
        if not self.commit_updates_to_github():
            return False

        # Update memory log
        if not self.update_memory_sync_log():
            return False

        logger.info("=" * 60)
        logger.info("✅ AETHER CLOUD-TO-HOME SYNC COMPLETE")
        logger.info("=" * 60)
        return True


if __name__ == "__main__":
    syncer = AETHERCloudToHome()
    success = syncer.sync()
    exit(0 if success else 1)
