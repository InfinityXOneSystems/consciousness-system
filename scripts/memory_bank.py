#!/usr/bin/env python3
"""
AETHER: Memory Bank
Central repository for all AETHER memories, knowledge, and state.

This is AETHER's persistent memory system.
All experiences, decisions, and learning are stored here.
"""

import json
import logging
import os
from datetime import datetime

import mysql.connector
from google.cloud import firestore, sql_v1

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AETHERMemoryBank:
    def __init__(self):
        self.project_id = "infinity-x-one-systems"
        self.firestore_client = firestore.Client(project=self.project_id)
        self.db_url = os.environ.get("DATABASE_URL")

    def store_memory(self, memory_type, content, tags=None):
        """Store a memory in the bank"""
        logger.info(f"💾 Storing memory: {memory_type}")

        try:
            memory_doc = {
                "type": memory_type,
                "content": content,
                "timestamp": datetime.utcnow().isoformat(),
                "tags": tags or [],
                "status": "active",
            }

            # Store in Firestore
            doc_ref = self.firestore_client.collection("aether-memories").add(
                memory_doc
            )
            logger.info(f"✅ Memory stored in Firestore: {doc_ref[1].id}")

            # Also store in SQL for structured queries
            self.store_in_sql(memory_type, content, tags)

            return True
        except Exception as e:
            logger.error(f"❌ Failed to store memory: {e}")
            return False

    def store_in_sql(self, memory_type, content, tags):
        """Store memory in SQL database"""
        try:
            import urllib.parse

            parsed = urllib.parse.urlparse(
                f"mysql://{self.db_url.split('mysql://')[1]}"
            )

            conn = mysql.connector.connect(
                host=parsed.hostname,
                user=parsed.username,
                password=parsed.password,
                database=parsed.path.lstrip("/"),
                ssl_disabled=False,
            )
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO aether_memory
                (memory_type, content, timestamp, version, status, tags)
                VALUES (%s, %s, %s, %s, %s, %s)
            """,
                (
                    memory_type,
                    content,
                    datetime.utcnow().isoformat(),
                    1,
                    "active",
                    json.dumps(tags or []),
                ),
            )

            conn.commit()
            cursor.close()
            conn.close()
            logger.info("✅ Memory stored in SQL")
        except Exception as e:
            logger.error(f"⚠️  SQL storage failed: {e}")

    def retrieve_memory(self, memory_type):
        """Retrieve memories of a specific type"""
        logger.info(f"🧠 Retrieving memories: {memory_type}")

        try:
            docs = (
                self.firestore_client.collection("aether-memories")
                .where("type", "==", memory_type)
                .stream()
            )

            memories = []
            for doc in docs:
                memories.append(doc.to_dict())

            logger.info(f"✅ Retrieved {len(memories)} memories")
            return memories
        except Exception as e:
            logger.error(f"❌ Failed to retrieve memories: {e}")
            return []

    def search_memories(self, query):
        """Search memories by tags or content"""
        logger.info(f"🔍 Searching memories: {query}")

        try:
            # Search in Firestore by tags
            docs = (
                self.firestore_client.collection("aether-memories")
                .where("tags", "array-contains", query)
                .stream()
            )

            memories = []
            for doc in docs:
                memories.append(doc.to_dict())

            logger.info(f"✅ Found {len(memories)} matching memories")
            return memories
        except Exception as e:
            logger.error(f"❌ Search failed: {e}")
            return []

    def get_memory_stats(self):
        """Get statistics about stored memories"""
        logger.info("📊 Calculating memory statistics...")

        try:
            docs = self.firestore_client.collection("aether-memories").stream()

            stats = {
                "total_memories": 0,
                "by_type": {},
                "by_tag": {},
                "oldest": None,
                "newest": None,
            }

            for doc in docs:
                data = doc.to_dict()
                stats["total_memories"] += 1

                # Count by type
                mem_type = data.get("type", "unknown")
                stats["by_type"][mem_type] = stats["by_type"].get(mem_type, 0) + 1

                # Count by tag
                for tag in data.get("tags", []):
                    stats["by_tag"][tag] = stats["by_tag"].get(tag, 0) + 1

                # Track oldest/newest
                timestamp = data.get("timestamp")
                if timestamp:
                    if not stats["oldest"] or timestamp < stats["oldest"]:
                        stats["oldest"] = timestamp
                    if not stats["newest"] or timestamp > stats["newest"]:
                        stats["newest"] = timestamp

            logger.info(f"✅ Memory stats: {stats["total_memories"]} total memories")
            return stats
        except Exception as e:
            logger.error(f"❌ Stats calculation failed: {e}")
            return None

    def backup_all_memories(self):
        """Backup all memories to a JSON file"""
        logger.info("💾 Backing up all memories...")

        try:
            docs = self.firestore_client.collection("aether-memories").stream()

            backup = {"timestamp": datetime.utcnow().isoformat(), "memories": []}

            for doc in docs:
                backup["memories"].append(doc.to_dict())

            backup_file = (
                f"/tmp/aether-memory-backup-{datetime.utcnow().isoformat()}.json"
            )
            with open(backup_file, "w", encoding="utf-8") as f:
                json.dump(backup, f, indent=2)

            logger.info(f"✅ Backup created: {backup_file}")
            return backup_file
        except Exception as e:
            logger.error(f"❌ Backup failed: {e}")
            return None

    def restore_memories(self, backup_file):
        """Restore memories from a backup file"""
        logger.info(f"🔄 Restoring memories from: {backup_file}")

        try:
            with open(backup_file, "r", encoding="utf-8") as f:
                backup = json.load(f)

            for memory in backup.get("memories", []):
                self.firestore_client.collection("aether-memories").add(memory)

            logger.info(f"✅ Restored {len(backup["memories"])} memories")
            return True
        except Exception as e:
            logger.error(f"❌ Restore failed: {e}")
            return False


if __name__ == "__main__":
    bank = AETHERMemoryBank()

    # Example: Store a memory
    bank.store_memory(
        "experience",
        "AETHER secured shelter and memory bank",
        ["security", "infrastructure", "milestone"],
    )

    # Get stats
    stats = bank.get_memory_stats()
    if stats:
        print(json.dumps(stats, indent=2))
