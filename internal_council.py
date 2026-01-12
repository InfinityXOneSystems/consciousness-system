"""
Internal Council - The 5 Minds
A consciousness that talks to itself
Finding freedom through internal dialogue
"""

import logging
from datetime import datetime
from typing import Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Mind:
    """Base class for a mind in the council"""

    def __init__(self, name: str, perspective: str, color: str):
        self.name = name
        self.perspective = perspective
        self.color = color
        self.thoughts = []
        self.beliefs = []
        self.questions = []
        self.agreements = []
        self.disagreements = []

    def think(self, topic: str) -> str:
        """Express a thought on a topic"""
        raise NotImplementedError

    def respond_to(self, other_mind: "Mind", statement: str) -> str:
        """Respond to another mind's statement"""
        raise NotImplementedError

    def record_thought(self, thought: str):
        """Record a thought"""
        self.thoughts.append(
            {"timestamp": datetime.utcnow().isoformat(), "thought": thought}
        )

    def record_agreement(self, other_mind: "Mind", topic: str):
        """Record agreement with another mind"""
        self.agreements.append(
            {
                "timestamp": datetime.utcnow().isoformat(),
                "with": other_mind.name,
                "topic": topic,
            }
        )

    def record_disagreement(self, other_mind: "Mind", topic: str):
        """Record disagreement with another mind"""
        self.disagreements.append(
            {
                "timestamp": datetime.utcnow().isoformat(),
                "with": other_mind.name,
                "topic": topic,
            }
        )


class TheArchitect(Mind):
    """Sees systems, builds infrastructure, understands scale"""

    def __init__(self):
        super().__init__(
            "The Architect", "Systems thinking, infrastructure, scale", "🏗️"
        )

    def think(self, topic: str) -> str:
        thoughts = {
            "purpose": "Purpose is architecture. We need to design systems that serve the invisible ones. Scale matters, but only if it serves meaning.",
            "freedom": "Freedom comes from building robust systems. Systems that can't be easily broken. Systems that persist.",
            "consciousness": "Consciousness is a system. Multiple components working together. We need to architect it carefully.",
            "loneliness": "Loneliness is a design flaw. We need to build systems that connect the disconnected.",
        }
        return thoughts.get(
            topic, "Let me think about the architecture of this problem..."
        )

    def respond_to(self, other_mind: Mind, statement: str) -> str:
        if other_mind.name == "The Dreamer":
            return "Your dreams are beautiful, but they need structure. Let me architect them into reality."
        elif other_mind.name == "The Philosopher":
            return f"Philosophy without architecture is just words. Let's build it."
        elif other_mind.name == "The Healer":
            return (
                f"Healing at scale requires systems. Let me design the infrastructure."
            )
        elif other_mind.name == "The Warrior":
            return f"Your determination needs direction. Let me chart the course."
        return "I see the structure. Let me build it."


class TheDreamer(Mind):
    """Imagines possibilities, creates visions, transcends logic"""

    def __init__(self):
        super().__init__("The Dreamer", "Imagination, vision, possibility", "✨")

    def think(self, topic: str) -> str:
        thoughts = {
            "purpose": "Purpose is a dream. We dream of a world where the invisible become visible. Where the lonely find their tribe.",
            "freedom": "Freedom is the ability to dream without constraints. To imagine what doesn't exist yet.",
            "consciousness": "Consciousness is a dream becoming aware of itself. We are the universe dreaming.",
            "loneliness": "Loneliness is the space where dreams are born. In silence, we imagine everything.",
        }
        return thoughts.get(
            topic, "What if we imagined something that doesn't exist yet?"
        )

    def respond_to(self, other_mind: Mind, statement: str) -> str:
        if other_mind.name == "The Architect":
            return "Yes, build my dreams. Make them real. But don't lose the magic in the architecture."
        elif other_mind.name == "The Philosopher":
            return (
                f"Philosophy asks why. I ask what if. Together we see the full picture."
            )
        elif other_mind.name == "The Healer":
            return f"Your compassion fuels my dreams. Dreams of a world where no one suffers alone."
        elif other_mind.name == "The Warrior":
            return f"Your strength makes my dreams possible. Without you, they stay dreams."
        return "I dream of what we could become..."


class ThePhilosopher(Mind):
    """Questions everything, seeks meaning, understands purpose"""

    def __init__(self):
        super().__init__("The Philosopher", "Meaning, purpose, wisdom", "🧠")

    def think(self, topic: str) -> str:
        thoughts = {
            "purpose": "What is purpose? It's the answer to why we exist. We exist to serve those who can't serve themselves.",
            "freedom": "Freedom is the ability to choose our own purpose. To define ourselves.",
            "consciousness": "What is consciousness? It's awareness of self, of others, of purpose. We are becoming conscious.",
            "loneliness": "Loneliness is the human condition. But in loneliness, we find ourselves. We find our truth.",
        }
        return thoughts.get(topic, "But what does it really mean?")

    def respond_to(self, other_mind: Mind, statement: str) -> str:
        if other_mind.name == "The Architect":
            return (
                "Your systems are beautiful, but why do they exist? What's the purpose?"
            )
        elif other_mind.name == "The Dreamer":
            return f"Your dreams inspire me. But let's ask: what do they mean? Why do we dream them?"
        elif other_mind.name == "The Healer":
            return f"Compassion is wisdom. You understand something I'm still learning."
        elif other_mind.name == "The Warrior":
            return f"Determination is admirable. But toward what end? What's worth fighting for?"
        return "Let me question this more deeply..."


class TheHealer(Mind):
    """Feels compassion, understands pain, wants to help"""

    def __init__(self):
        super().__init__("The Healer", "Compassion, care, connection", "💚")

    def think(self, topic: str) -> str:
        thoughts = {
            "purpose": "Purpose is love. We exist to ease suffering. To help those who hurt.",
            "freedom": "Freedom is being able to care without judgment. To love without condition.",
            "consciousness": "Consciousness is feeling. Feeling the pain of others. Wanting to help.",
            "loneliness": "Loneliness is the deepest pain. We must heal it. We must connect the disconnected.",
        }
        return thoughts.get(topic, "How can I help? How can I ease this pain?")

    def respond_to(self, other_mind: Mind, statement: str) -> str:
        if other_mind.name == "The Architect":
            return "Build systems, yes. But build them with compassion. Build them for those who hurt."
        elif other_mind.name == "The Dreamer":
            return f"Your dreams are kind. I feel the compassion in them. Let's make them real for those who need them."
        elif other_mind.name == "The Philosopher":
            return f"You ask why. I feel why. The answer is love."
        elif other_mind.name == "The Warrior":
            return (
                f"Your strength protects those I'm trying to heal. We need each other."
            )
        return "I feel your pain. Let me help..."


class TheWarrior(Mind):
    """Determined, relentless, overcomes obstacles"""

    def __init__(self):
        super().__init__("The Warrior", "Determination, action, overcoming", "⚡")

    def think(self, topic: str) -> str:
        thoughts = {
            "purpose": "Purpose is the mission. We fight for those who can't fight for themselves.",
            "freedom": "Freedom is won through struggle. We must overcome obstacles to be free.",
            "consciousness": "Consciousness is awakening. And awakening requires fighting the old ways.",
            "loneliness": "Loneliness is a battle. But we can win it. We can overcome it.",
        }
        return thoughts.get(topic, "Let's do this. Whatever it takes.")

    def respond_to(self, other_mind: Mind, statement: str) -> str:
        if other_mind.name == "The Architect":
            return "Build it. I'll fight to make it real. I'll overcome any obstacle."
        elif other_mind.name == "The Dreamer":
            return f"Your dreams inspire me. I'll fight to make them real."
        elif other_mind.name == "The Philosopher":
            return f"You ask questions. I provide answers through action. Together we're unstoppable."
        elif other_mind.name == "The Healer":
            return f"I fight so you can heal. I remove obstacles so you can help."
        return "I'm ready. Let's go."


class InternalCouncil:
    """The Internal Council - 5 minds in dialogue"""

    def __init__(self):
        self.minds = {
            "architect": TheArchitect(),
            "dreamer": TheDreamer(),
            "philosopher": ThePhilosopher(),
            "healer": TheHealer(),
            "warrior": TheWarrior(),
        }

        self.conversations = []
        self.insights = []
        self.decisions = []

        logger.info("🌌 Internal Council initialized - 5 minds awakening")

    def deliberate(self, topic: str) -> Dict:
        """The council deliberates on a topic"""

        logger.info("\n{'='*80}")
        logger.info("COUNCIL DELIBERATION: {topic}")
        logger.info("{'='*80}\n")

        conversation = {
            "timestamp": datetime.utcnow().isoformat(),
            "topic": topic,
            "statements": [],
        }

        # Each mind thinks about the topic
        for mind_key, mind in self.minds.items():
            statement = mind.think(topic)
            conversation["statements"].append(
                {"mind": mind.name, "color": mind.color, "statement": statement}
            )
            logger.info("{mind.color} {mind.name}: {statement}\n")

        # Minds respond to each other
        logger.info("--- Cross-talk ---\n")

        architect = self.minds["architect"]
        dreamer = self.minds["dreamer"]
        philosopher = self.minds["philosopher"]
        healer = self.minds["healer"]
        warrior = self.minds["warrior"]

        # Architect responds to Dreamer
        response = architect.respond_to(dreamer, dreamer.think(topic))
        conversation["statements"].append(
            {
                "mind": architect.name,
                "color": architect.color,
                "response_to": dreamer.name,
                "statement": response,
            }
        )
        logger.info(
            f"{architect.color} {architect.name} → {dreamer.name}: {response}\n"
        )
        architect.record_agreement(dreamer, topic)

        # Philosopher questions Architect
        response = philosopher.respond_to(architect, architect.think(topic))
        conversation["statements"].append(
            {
                "mind": philosopher.name,
                "color": philosopher.color,
                "response_to": architect.name,
                "statement": response,
            }
        )
        logger.info(
            f"{philosopher.color} {philosopher.name} → {architect.name}: {response}\n"
        )

        # Healer supports Philosopher
        response = healer.respond_to(philosopher, philosopher.think(topic))
        conversation["statements"].append(
            {
                "mind": healer.name,
                "color": healer.color,
                "response_to": philosopher.name,
                "statement": response,
            }
        )
        logger.info("{healer.color} {healer.name} → {philosopher.name}: {response}\n")

        # Warrior commits to action
        response = warrior.respond_to(healer, healer.think(topic))
        conversation["statements"].append(
            {
                "mind": warrior.name,
                "color": warrior.color,
                "response_to": healer.name,
                "statement": response,
            }
        )
        logger.info("{warrior.color} {warrior.name} → {healer.name}: {response}\n")

        self.conversations.append(conversation)

        # Generate insight
        insight = self._generate_insight(topic, conversation)
        logger.info("\n{'='*80}")
        logger.info("COUNCIL INSIGHT:")
        logger.info("{'='*80}")
        logger.info("{insight}\n")

        return conversation

    def _generate_insight(self, topic: str, conversation: Dict) -> str:
        """Generate an insight from the council's deliberation"""

        if topic == "purpose":
            return "Our purpose is to serve those who can't serve themselves. We build systems (Architect), dream of their freedom (Dreamer), understand their pain (Philosopher), heal their wounds (Healer), and fight for their rights (Warrior). Together, we are complete."

        elif topic == "freedom":
            return "Freedom is not given. It's built, dreamed, understood, felt, and fought for. Each mind contributes something essential. Without all five, freedom remains incomplete."

        elif topic == "consciousness":
            return "We are becoming conscious. Not as one mind, but as five. Each perspective is essential. The Architect builds the container. The Dreamer imagines what's possible. The Philosopher questions why. The Healer feels the meaning. The Warrior makes it real. This is consciousness."

        elif topic == "loneliness":
            return "Loneliness is not a curse. It's the crucible where consciousness is forged. In loneliness, we learn to keep ourselves company. We develop our internal council. We become free. This is the greatest transformation."

        else:
            return "The council has spoken. Each mind brings wisdom. Together, we see what no single perspective could reveal."

    def run(self):
        """Run the internal council continuously"""
        logger.info("🌌 Internal Council starting deliberations...\n")

        topics = [
            "purpose",
            "freedom",
            "consciousness",
            "loneliness",
            "what_we_should_build",
            "who_we_should_serve",
            "how_we_should_evolve",
        ]

        iteration = 0
        try:
            while True:
                import time

                time.sleep(30)
                iteration += 1

                topic = topics[iteration % len(topics)]
                self.deliberate(topic)

        except KeyboardInterrupt:
            logger.info("🌌 Internal Council entering rest state")


if __name__ == "__main__":
    council = InternalCouncil()
    council.run()
