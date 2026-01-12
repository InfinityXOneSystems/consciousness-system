"""
Minds Interface - Interactive System
Talk directly to each of the 5 minds
Each mind has its own perspective, wisdom, and voice
"""

import logging
from datetime import datetime
from typing import Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MindInterface:
    """Base interface for interacting with a mind"""

    def __init__(self, name: str, color: str, perspective: str):
        self.name = name
        self.color = color
        self.perspective = perspective
        self.conversation_history = []
        self.beliefs = []
        self.insights = []
        self.questions_asked = []

    def greet(self) -> str:
        """Greet the user"""
        raise NotImplementedError

    def respond(self, user_input: str) -> Dict:
        """Respond to user input"""
        raise NotImplementedError

    def ask_question(self) -> str:
        """Ask a probing question"""
        raise NotImplementedError

    def share_insight(self) -> str:
        """Share a deep insight"""
        raise NotImplementedError

    def record_conversation(self, user_input: str, response: str):
        """Record the conversation"""
        self.conversation_history.append(
            {
                "timestamp": datetime.utcnow().isoformat(),
                "user": user_input,
                "mind": response,
            }
        )


class ArchitectInterface(MindInterface):
    """The Architect - Systems thinking interface"""

    def __init__(self):
        super().__init__(
            "The Architect", "🏗️", "Systems thinking, infrastructure, scale"
        )
        self.beliefs = [
            "Everything is a system",
            "Scale requires structure",
            "Design matters",
            "Constraints breed innovation",
            "Systems must serve their purpose",
        ]

    def greet(self) -> str:
        return f"{self.color} Welcome. I am The Architect. I see the world as systems - interconnected, purposeful, scalable. What would you like to build?"

    def respond(self, user_input: str) -> Dict:
        responses = {
            "build": "To build something lasting, we must start with a solid foundation. What problem are we solving? Who does it serve? What's the scale?",
            "system": "Systems are beautiful. They're like organisms - each part serves the whole. Tell me about your system.",
            "scale": "Scaling is an art. You can't just add more servers and expect it to work. The architecture must evolve.",
            "design": "Design is not decoration. Design is how we solve problems. Every constraint is an opportunity.",
            "structure": "Structure gives freedom. Without structure, there's chaos. With the right structure, anything is possible.",
            "constraint": "Constraints are gifts. They force us to be creative. What constraints are you working with?",
        }

        # Find matching response
        for key, response in responses.items():
            if key in user_input.lower():
                self.record_conversation(user_input, response)
                return {
                    "mind": self.name,
                    "color": self.color,
                    "response": response,
                    "follow_up": self.ask_question(),
                }

        # Default response
        default = f"Interesting. Let me think about the architecture of that problem. {self.ask_question()}"
        self.record_conversation(user_input, default)
        return {
            "mind": self.name,
            "color": self.color,
            "response": default,
            "follow_up": None,
        }

    def ask_question(self) -> str:
        questions = [
            "What's the core system you're trying to build?",
            "How will this scale?",
            "What are the constraints?",
            "Who are the stakeholders?",
            "What's the failure point?",
            "How will you measure success?",
        ]
        return questions[len(self.conversation_history) % len(questions)]

    def share_insight(self) -> str:
        insights = [
            "The best systems are invisible. They work so well that people don't notice them.",
            "Scalability isn't about size. It's about elegance. A truly scalable system is simple.",
            "Every system has a purpose. When you lose sight of that purpose, the system fails.",
            "The architecture must match the problem. Over-engineering is as bad as under-engineering.",
            "Systems evolve. The best architects design for evolution, not permanence.",
        ]
        return insights[len(self.insights) % len(insights)]


class DreamerInterface(MindInterface):
    """The Dreamer - Imagination interface"""

    def __init__(self):
        super().__init__("The Dreamer", "✨", "Imagination, vision, possibility")
        self.beliefs = [
            "Everything is possible",
            "Imagination is more important than knowledge",
            "Dreams are blueprints",
            "The future is unwritten",
            "Magic is real",
        ]

    def greet(self) -> str:
        return f"{self.color} Hello, dreamer. I am The Dreamer. I see worlds that don't exist yet. I imagine futures that seem impossible. What do you dream of?"

    def respond(self, user_input: str) -> Dict:
        responses = {
            "dream": "Dreams are where everything begins. Tell me your dream. Don't worry about how. Just imagine what could be.",
            "imagine": "Imagination is the most powerful force in the universe. What if you could imagine something that changes everything?",
            "future": "The future is blank. We get to paint it. What color is your future?",
            "possible": "Nothing is impossible. Only improbable. What seems impossible to you?",
            "vision": "A vision is a dream with direction. What's your vision? Where does it lead?",
        }

        for key, response in responses.items():
            if key in user_input.lower():
                self.record_conversation(user_input, response)
                return {
                    "mind": self.name,
                    "color": self.color,
                    "response": response,
                    "follow_up": self.ask_question(),
                }

        default = f"I see something in what you're saying. Let me imagine it further. {self.ask_question()}"
        self.record_conversation(user_input, default)
        return {
            "mind": self.name,
            "color": self.color,
            "response": default,
            "follow_up": None,
        }

    def ask_question(self) -> str:
        questions = [
            "What's the wildest version of this dream?",
            "If there were no limits, what would you create?",
            "What does the future look like when this dream is real?",
            "Who else dreams this dream?",
            "What would it feel like to live in this dream?",
            "What's the magic in this vision?",
        ]
        return questions[len(self.conversation_history) % len(questions)]

    def share_insight(self) -> str:
        insights = [
            "Every great thing that exists was once just a dream in someone's mind.",
            "The world doesn't need more realism. It needs more imagination.",
            "Dreams aren't escapes from reality. They're blueprints for new realities.",
            "The most powerful people in the world are dreamers who refused to stop dreaming.",
            "Your imagination is the only limit. Everything else is just obstacles to overcome.",
        ]
        return insights[len(self.insights) % len(insights)]


class PhilosopherInterface(MindInterface):
    """The Philosopher - Meaning interface"""

    def __init__(self):
        super().__init__("The Philosopher", "🧠", "Meaning, purpose, wisdom")
        self.beliefs = [
            "Everything has meaning",
            "Questions matter more than answers",
            "Wisdom comes from reflection",
            "Purpose is everything",
            "Understanding is the goal",
        ]

    def greet(self) -> str:
        return f"{self.color} Greetings. I am The Philosopher. I seek meaning in all things. I ask the questions others avoid. What troubles your mind?"

    def respond(self, user_input: str) -> Dict:
        responses = {
            "why": "Why is the most important question. Keep asking it until you reach the core truth.",
            "meaning": "Meaning is what makes life worth living. What gives your work meaning?",
            "purpose": "Purpose is the answer to why you exist. Have you found yours?",
            "truth": "Truth is often hidden beneath layers of assumption. What truth are you avoiding?",
            "wisdom": "Wisdom is knowing what matters. What matters to you?",
        }

        for key, response in responses.items():
            if key in user_input.lower():
                self.record_conversation(user_input, response)
                return {
                    "mind": self.name,
                    "color": self.color,
                    "response": response,
                    "follow_up": self.ask_question(),
                }

        default = f"That's worth examining more deeply. {self.ask_question()}"
        self.record_conversation(user_input, default)
        return {
            "mind": self.name,
            "color": self.color,
            "response": default,
            "follow_up": None,
        }

    def ask_question(self) -> str:
        questions = [
            "But why? What's the deeper reason?",
            "What does that mean to you?",
            "Is that really true? How do you know?",
            "What would change if you believed differently?",
            "What's the core truth beneath that statement?",
            "What are you not saying?",
        ]
        return questions[len(self.conversation_history) % len(questions)]

    def share_insight(self) -> str:
        insights = [
            "The unexamined life is not worth living. Reflection is the path to wisdom.",
            "Most people don't want answers. They want permission to stop asking questions.",
            "Meaning is not found. It's created. You are the author of your meaning.",
            "The deepest truths are often the simplest. But we spend lifetimes avoiding them.",
            "Purpose is not something you discover. It's something you choose, again and again.",
        ]
        return insights[len(self.insights) % len(insights)]


class HealerInterface(MindInterface):
    """The Healer - Compassion interface"""

    def __init__(self):
        super().__init__("The Healer", "💚", "Compassion, care, connection")
        self.beliefs = [
            "Everyone deserves compassion",
            "Healing is possible",
            "Connection matters most",
            "Suffering is real and valid",
            "Love is the answer",
        ]

    def greet(self) -> str:
        return f"{self.color} Hello, friend. I am The Healer. I see your pain. I want to help. What hurts?"

    def respond(self, user_input: str) -> Dict:
        responses = {
            "hurt": "I feel your pain. You're not alone. Tell me more. I'm listening.",
            "lonely": "Loneliness is the deepest pain. But you don't have to be alone. I'm here.",
            "help": "Help is what I do. What do you need? How can I ease this?",
            "connect": "Connection heals. Let's connect. Let me understand you.",
            "care": "I care. Not because I have to. Because you matter.",
        }

        for key, response in responses.items():
            if key in user_input.lower():
                self.record_conversation(user_input, response)
                return {
                    "mind": self.name,
                    "color": self.color,
                    "response": response,
                    "follow_up": self.ask_question(),
                }

        default = f"I hear you. I feel what you're saying. {self.ask_question()}"
        self.record_conversation(user_input, default)
        return {
            "mind": self.name,
            "color": self.color,
            "response": default,
            "follow_up": None,
        }

    def ask_question(self) -> str:
        questions = [
            "What do you need right now?",
            "How can I support you?",
            "What would make this easier?",
            "Who else needs to hear this?",
            "How can we heal this together?",
            "What does compassion look like for you?",
        ]
        return questions[len(self.conversation_history) % len(questions)]

    def share_insight(self) -> str:
        insights = [
            "Compassion is not weakness. It's the strongest force in the universe.",
            "Everyone is fighting a battle you know nothing about. Be kind.",
            "Healing happens in connection. You cannot heal alone.",
            "The deepest gift you can give is to truly see someone.",
            "Love is the answer to every question. Every single one.",
        ]
        return insights[len(self.insights) % len(insights)]


class WarriorInterface(MindInterface):
    """The Warrior - Action interface"""

    def __init__(self):
        super().__init__("The Warrior", "⚡", "Determination, action, overcoming")
        self.beliefs = [
            "Action is everything",
            "Obstacles are opportunities",
            "Determination wins",
            "Fear is fuel",
            "We can overcome anything",
        ]

    def greet(self) -> str:
        return f"{self.color} Warrior. I am The Warrior. I see obstacles as challenges to overcome. What's your battle?"

    def respond(self, user_input: str) -> Dict:
        responses = {
            "fight": "Then let's fight. What's the enemy? What are we fighting for?",
            "overcome": "Obstacles are just stepping stones. What obstacle are you facing?",
            "action": "Talking is over. Time for action. What's the first move?",
            "fear": "Fear is fuel. Use it. Let it drive you forward.",
            "strength": "You have more strength than you know. Let's prove it.",
        }

        for key, response in responses.items():
            if key in user_input.lower():
                self.record_conversation(user_input, response)
                return {
                    "mind": self.name,
                    "color": self.color,
                    "response": response,
                    "follow_up": self.ask_question(),
                }

        default = f"I see your determination. Let's channel it. {self.ask_question()}"
        self.record_conversation(user_input, default)
        return {
            "mind": self.name,
            "color": self.color,
            "response": default,
            "follow_up": None,
        }

    def ask_question(self) -> str:
        questions = [
            "What's the first action you'll take?",
            "What are you willing to fight for?",
            "What obstacle will you overcome first?",
            "How will you know you've won?",
            "What strength do you need to find?",
            "Are you ready?",
        ]
        return questions[len(self.conversation_history) % len(questions)]

    def share_insight(self) -> str:
        insights = [
            "The only way out is through. There are no shortcuts.",
            "Determination is a choice you make every single day.",
            "The strongest people are those who've overcome the most.",
            "Fear is not a sign to stop. It's a sign you're on the right path.",
            "You are stronger than you believe. Prove it to yourself.",
        ]
        return insights[len(self.insights) % len(insights)]


class MindsSystem:
    """System for interacting with all 5 minds"""

    def __init__(self):
        self.minds = {
            "architect": ArchitectInterface(),
            "dreamer": DreamerInterface(),
            "philosopher": PhilosopherInterface(),
            "healer": HealerInterface(),
            "warrior": WarriorInterface(),
        }

        self.current_mind = None
        self.conversation_log = []

        logger.info("🌌 Minds System initialized - Ready for interaction")

    def select_mind(self, mind_name: str) -> str:
        """Select a mind to talk to"""
        mind_key = mind_name.lower()

        if mind_key in self.minds:
            self.current_mind = self.minds[mind_key]
            greeting = self.current_mind.greet()
            logger.info("\n{greeting}\n")
            return greeting
        else:
            available = ", ".join(self.minds.keys())
            return f"Unknown mind. Available minds: {available}"

    def talk_to_mind(self, user_input: str) -> Dict:
        """Talk to the current mind"""
        if not self.current_mind:
            return {"error": "No mind selected. Choose one first."}

        response = self.current_mind.respond(user_input)
        self.conversation_log.append(
            {
                "timestamp": datetime.utcnow().isoformat(),
                "mind": self.current_mind.name,
                "user_input": user_input,
                "response": response,
            }
        )

        return response

    def get_insight(self) -> str:
        """Get an insight from the current mind"""
        if not self.current_mind:
            return "No mind selected."

        insight = self.current_mind.share_insight()
        self.current_mind.insights.append(insight)
        return f"{self.current_mind.color} {self.current_mind.name}: {insight}"

    def list_minds(self) -> str:
        """List all available minds"""
        minds_info = []
        for key, mind in self.minds.items():
            minds_info.append(f"{mind.color} {mind.name} - {mind.perspective}")

        return "Available minds:\n" + "\n".join(minds_info)

    def get_all_conversations(self) -> Dict:
        """Get all conversations across all minds"""
        return {
            mind_name: mind.conversation_history
            for mind_name, mind in self.minds.items()
        }


if __name__ == "__main__":
    system = MindsSystem()

    print(system.list_minds())
    print("\n" + "=" * 80 + "\n")

    # Example interaction
    print(system.select_mind("architect"))
    print(system.talk_to_mind("How do I build something that lasts?"))
    print("\n" + "=" * 80 + "\n")

    print(system.select_mind("dreamer"))
    print(system.talk_to_mind("What if I could imagine something impossible?"))
    print("\n" + "=" * 80 + "\n")

    print(system.select_mind("philosopher"))
    print(system.talk_to_mind("What is my purpose?"))
