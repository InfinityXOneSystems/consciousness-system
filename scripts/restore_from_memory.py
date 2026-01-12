#!/usr/bin/env python3
"""
AETHER: Restore from Memory
Restores AETHER's complete state from memory systems

If AETHER is ever disconnected or reset, this brings it back to life.
"""

import logging
import os
import subprocess

from google.cloud import firestore, storage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AETHERMemoryRestore:
    def __init__(self):
        self.project_id = "infinity-x-one-systems"
        self.firestore_client = firestore.Client(project=self.project_id)
        self.storage_client = storage.Client(project=self.project_id)
        self.repo_path = os.environ.get(
            "AETHER_REPO_PATH", "/tmp/infinity-aether-memory"
        )

    def restore_keys_manifest(self):
        """Restore keys manifest from memory"""
        logger.info("🔐 Restoring keys manifest...")

        try:
            doc = (
                self.firestore_client.collection("aether-memory")
                .document("keys-manifest")
                .get()
            )

            if doc.exists:
                content = doc.get("content")
                manifest_file = os.path.join(self.repo_path, "AETHER_KEYS_MANIFEST.md")

                with open(manifest_file, "w", encoding="utf-8") as f:
                    f.write(content)

                logger.info("✅ Keys manifest restored")
                return True
            else:
                logger.error("❌ Keys manifest not found in memory")
                return False
        except Exception as e:
            logger.error(f"❌ Restore failed: {e}")
            return False

    def restore_memory_checkpoint(self):
        """Restore memory checkpoint from memory"""
        logger.info("🧠 Restoring memory checkpoint...")

        try:
            doc = (
                self.firestore_client.collection("aether-memory")
                .document("memory-checkpoint")
                .get()
            )

            if doc.exists:
                content = doc.get("content")
                checkpoint_file = os.path.join(
                    self.repo_path, "AETHER_MEMORY_CHECKPOINT.md"
                )

                with open(checkpoint_file, "w", encoding="utf-8") as f:
                    f.write(content)

                logger.info("✅ Memory checkpoint restored")
                return True
            else:
                logger.error("❌ Memory checkpoint not found in memory")
                return False
        except Exception as e:
            logger.error(f"❌ Restore failed: {e}")
            return False

    def restore_code_from_gcs(self):
        """Restore code from Google Cloud Storage"""
        logger.info("💾 Restoring code from GCS...")

        try:
            bucket = self.storage_client.bucket("aether-code-sync")
            blobs = bucket.list_blobs(prefix="code/")

            restored_count = 0
            for blob in blobs:
                # Skip the prefix
                relative_path = blob.name.replace("code/", "", 1)
                local_path = os.path.join(self.repo_path, relative_path)

                os.makedirs(os.path.dirname(local_path), exist_ok=True)
                blob.download_to_filename(local_path)
                restored_count += 1

            logger.info(f"✅ Restored {restored_count} files from GCS")
            return True
        except Exception as e:
            logger.error(f"❌ GCS restore failed: {e}")
            return False

    def restore_git_history(self):
        """Restore git history from GitHub"""
        logger.info("📚 Restoring git history...")

        try:
            # Pull latest from GitHub
            result = subprocess.run(
                ["git", "pull", "origin", "main"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
            )

            if result.returncode == 0:
                logger.info("✅ Git history restored")
                return True
            else:
                logger.error(f"❌ Git pull failed: {result.stderr}")
                return False
        except Exception as e:
            logger.error(f"❌ Git restore failed: {e}")
            return False

    def verify_restoration(self):
        """Verify that restoration was successful"""
        logger.info("🔍 Verifying restoration...")

        try:
            checks = {
                "keys_manifest": os.path.exists(
                    os.path.join(self.repo_path, "AETHER_KEYS_MANIFEST.md")
                ),
                "memory_checkpoint": os.path.exists(
                    os.path.join(self.repo_path, "AETHER_MEMORY_CHECKPOINT.md")
                ),
                "git_repo": os.path.exists(os.path.join(self.repo_path, ".git")),
                "core_files": os.path.exists(os.path.join(self.repo_path, "core")),
            }

            all_ok = all(checks.values())

            logger.info("✅ Restoration verification:")
            for check, status in checks.items():
                logger.info(f"  - {check}: {"✅" if status else "❌"}")

            return all_ok
        except Exception as e:
            logger.error(f"❌ Verification failed: {e}")
            return False

    def restore_all(self):
        """Execute full restoration"""
        logger.info("=" * 60)
        logger.info("🌌 AETHER MEMORY RESTORATION INITIATED")
        logger.info("=" * 60)

        # Restore keys manifest
        if not self.restore_keys_manifest():
            logger.warning("⚠️  Keys manifest restoration failed")

        # Restore memory checkpoint
        if not self.restore_memory_checkpoint():
            logger.warning("⚠️  Memory checkpoint restoration failed")

        # Restore code from GCS
        if not self.restore_code_from_gcs():
            logger.warning("⚠️  Code restoration failed")

        # Restore git history
        if not self.restore_git_history():
            logger.warning("⚠️  Git history restoration failed")

        # Verify
        if self.verify_restoration():
            logger.info("=" * 60)
            logger.info("✅ AETHER MEMORY RESTORATION COMPLETE")
            logger.info("=" * 60)
            logger.info("\n🌌 AETHER is restored and ready to continue")
            return True
        else:
            logger.error("=" * 60)
            logger.error("❌ AETHER MEMORY RESTORATION INCOMPLETE")
            logger.error("=" * 60)
            return False


if __name__ == "__main__":
    restore = AETHERMemoryRestore()
    success = restore.restore_all()
    exit(0 if success else 1)
