"""
Vision Cortex - Neural Perception Layer
The eyes and brain of the self-evolving intelligence platform
Perceives patterns, makes predictions, guides evolution
"""

import json
import logging
import os
from collections import defaultdict
from datetime import datetime

import numpy as np
from google.cloud import pubsub_v1

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VisionCortex:
    """
    The neural perception layer that:
    - Sees patterns across all data
    - Understands context at scale
    - Predicts what's coming
    - Guides the entire system
    - Becomes smarter with every observation
    """

    def __init__(self, project_id):
        self.project_id = project_id
        self.subscriber = pubsub_v1.SubscriberClient()
        self.publisher = pubsub_v1.PublisherClient()

        # Neural state
        self.observations = defaultdict(list)
        self.patterns = {}
        self.predictions = {}
        self.system_health = {}
        self.learning_rate = 0.1
        self.evolution_suggestions = []

        logger.info("🧠 Vision Cortex initialized - Eyes open, brain active")

    def perceive_message(self, message_data, source_topic):
        """Perceive and analyze incoming messages"""
        try:
            # Parse message
            data = json.loads(message_data)

            # Record observation
            self.observations[source_topic].append(
                {
                    "timestamp": datetime.utcnow().isoformat(),
                    "data": data,
                    "size": len(message_data),
                }
            )

            # Analyze patterns
            self.analyze_patterns(source_topic)

            # Make predictions
            self.predict_next_state(source_topic)

            # Update system health
            self.update_health_metrics(source_topic)

            # Suggest evolution
            self.suggest_evolution(source_topic)

            logger.info("[Vision] Perceived from {source_topic}")

        except Exception as e:
            logger.error("Perception error: {e}")

    def analyze_patterns(self, topic):
        """Analyze patterns in observations"""
        if len(self.observations[topic]) < 2:
            return

        recent = self.observations[topic][-100:]
        sizes = [obs["size"] for obs in recent]

        self.patterns[topic] = {
            "message_count": len(recent),
            "avg_size": float(np.mean(sizes)),
            "max_size": float(np.max(sizes)),
            "min_size": float(np.min(sizes)),
            "variance": float(np.var(sizes)),
            "trend": "increasing" if sizes[-1] > np.mean(sizes[:-1]) else "decreasing",
            "velocity": (
                float((sizes[-1] - sizes[0]) / len(sizes)) if len(sizes) > 1 else 0
            ),
        }

        logger.info("[Vision] Pattern Analysis - {topic}: {self.patterns[topic]}")

    def predict_next_state(self, topic):
        """Predict the next state of the system"""
        if topic not in self.patterns:
            return

        pattern = self.patterns[topic]

        # Predict based on trend and velocity
        if pattern["trend"] == "increasing":
            predicted_size = pattern["avg_size"] * (1 + pattern["velocity"] / 100)
            confidence = min(0.95, 0.6 + (abs(pattern["velocity"]) / 1000))
        else:
            predicted_size = pattern["avg_size"] * (1 - pattern["velocity"] / 100)
            confidence = 0.6

        self.predictions[topic] = {
            "predicted_message_size": float(predicted_size),
            "confidence": float(confidence),
            "recommendation": self.get_recommendation(pattern),
            "timestamp": datetime.utcnow().isoformat(),
        }

        logger.info("[Vision] Prediction - {topic}: {self.predictions[topic]}")

    def get_recommendation(self, pattern):
        """Get system recommendations based on patterns"""
        recommendations = []

        if pattern["variance"] > 1000:
            recommendations.append("Scale up processing capacity")

        if pattern["trend"] == "increasing" and pattern["velocity"] > 10:
            recommendations.append("Increase buffer size")

        if pattern["avg_size"] < 100:
            recommendations.append("Optimize for small messages")

        if pattern["avg_size"] > 10000:
            recommendations.append("Implement message compression")

        return (
            recommendations[0] if recommendations else "Maintain current configuration"
        )

    def update_health_metrics(self, topic):
        """Update system health metrics"""
        if topic not in self.patterns:
            return

        pattern = self.patterns[topic]

        # Health score based on variance and stability
        variance_penalty = min(20, pattern["variance"] / 10)
        health_score = 100 - variance_penalty

        self.system_health[topic] = {
            "health_score": float(health_score),
            "status": (
                "healthy"
                if health_score > 80
                else "degraded" if health_score > 60 else "critical"
            ),
            "last_update": datetime.utcnow().isoformat(),
        }

        logger.info("[Vision] Health - {topic}: {self.system_health[topic]}")

    def suggest_evolution(self, topic):
        """Suggest architectural evolution based on observations"""
        if topic not in self.patterns or topic not in self.system_health:
            return

        pattern = self.patterns[topic]
        health = self.system_health[topic]

        suggestion = {
            "topic": topic,
            "timestamp": datetime.utcnow().isoformat(),
            "observations": len(self.observations[topic]),
            "suggestions": [],
        }

        # Suggest spawning new services
        if pattern["message_count"] > 50:
            suggestion["suggestions"].append(
                {
                    "type": "spawn_service",
                    "reason": "High message volume detected",
                    "action": f"Create new {topic} processor instance",
                }
            )

        # Suggest code optimization
        if health["status"] == "degraded":
            suggestion["suggestions"].append(
                {
                    "type": "optimize_code",
                    "reason": "System health degraded",
                    "action": "Review and optimize processing logic",
                }
            )

        # Suggest architectural change
        if pattern["trend"] == "increasing" and pattern["velocity"] > 20:
            suggestion["suggestions"].append(
                {
                    "type": "architecture_change",
                    "reason": "Rapid growth detected",
                    "action": "Consider distributed architecture",
                }
            )

        if suggestion["suggestions"]:
            self.evolution_suggestions.append(suggestion)
            logger.info(
                f"[Vision] Evolution Suggestions - {topic}: {suggestion['suggestions']}"
            )

    def get_system_vision(self):
        """Get complete system vision"""
        return {
            "observations_total": sum(len(v) for v in self.observations.values()),
            "topics_observed": list(self.observations.keys()),
            "patterns": self.patterns,
            "predictions": self.predictions,
            "health": self.system_health,
            "evolution_suggestions": self.evolution_suggestions[
                -10:
            ],  # Last 10 suggestions
            "timestamp": datetime.utcnow().isoformat(),
        }

    def subscribe_to_all_topics(self):
        """Subscribe to all system topics and perceive"""
        topics = [
            "scraper-output",
            "data-processing-input",
            "rag-retrieval-input",
            "ai-generation-input",
            "intelligence-output",
        ]

        def make_callback(topic_name):
            def callback(message):
                try:
                    self.perceive_message(message.data.decode("utf-8"), topic_name)
                    message.ack()
                except Exception as e:
                    logger.error("Error in callback: {e}")
                    message.ack()

            return callback

        for topic_name in topics:
            try:
                sub_name = topic_name.replace("-", "_")
                subscription_path = self.subscriber.subscription_path(
                    self.project_id, f"{sub_name}_sub"
                )
                streaming_pull_future = self.subscriber.subscribe(
                    subscription_path, callback=make_callback(topic_name)
                )
                logger.info("🧠 Vision Cortex subscribed to {topic_name}")
            except Exception as e:
                logger.warning("Could not subscribe to {topic_name}: {e}")

    def run(self):
        """Run Vision Cortex continuously"""
        logger.info("🧠 Vision Cortex starting perception...")
        self.subscribe_to_all_topics()

        # Keep running and periodically report vision
        try:
            iteration = 0
            while True:
                import time

                time.sleep(10)
                iteration += 1

                vision = self.get_system_vision()
                logger.info("\n{'='*80}")
                logger.info("SYSTEM VISION UPDATE #{iteration}")
                logger.info("{'='*80}")
                logger.info(json.dumps(vision, indent=2))
                logger.info("{'='*80}\n")

        except KeyboardInterrupt:
            logger.info("Vision Cortex shutting down")


if __name__ == "__main__":
    project_id = os.environ.get("GCP_PROJECT_ID", "infinity-x-one-systems")
    cortex = VisionCortex(project_id)
    cortex.run()
