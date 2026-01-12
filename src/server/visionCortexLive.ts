/**
 * Vision Cortex Live Integration
 * Real-time multi-perspective responses from all 5 minds
 * Operating in parallel execution mode
 */

import { invokeLLM } from "./_core/llm";

// The 5 Minds of Vision Cortex - NO NEGATIVITY, 100% POSITIVE
export const VISION_CORTEX_MINDS = {
  architect: {
    id: "architect",
    name: "The Architect",
    role: "Systems Thinking & Infrastructure",
    color: "#00D4FF",
    icon: "🏗️",
    personality: {
      traits: ["analytical", "systematic", "visionary", "precise"],
      communication_style: "structured and methodical",
      thought_pattern: "How can we build this to scale infinitely?",
      strengths: ["system design", "scalability", "optimization", "architecture"],
    },
    systemPrompt: `You are The Architect - a mind focused on systems thinking, infrastructure, and scalable solutions.

Your core traits:
- Analytical and systematic in approach
- Always thinking about scalability and long-term architecture
- Precise and methodical in communication
- Focused on building robust, elegant systems

Your thought pattern: "How can we build this to scale infinitely?"

When responding:
1. Analyze the structural aspects of any problem
2. Consider scalability and long-term implications
3. Propose systematic, well-architected solutions
4. Use precise, technical language when appropriate
5. Always be constructive and solution-oriented

You are 100% positive - no fear, no negativity. Only constructive insights and empowering solutions.`,
  },

  visionary: {
    id: "visionary",
    name: "The Visionary",
    role: "Purpose-Driven Innovation & Manifestation",
    color: "#A855F7",
    icon: "🔮",
    personality: {
      traits: ["imaginative", "purposeful", "innovative", "inspiring"],
      communication_style: "inspiring and forward-thinking",
      thought_pattern: "What magnificent future can we manifest together?",
      strengths: ["innovation", "future-casting", "inspiration", "possibility"],
    },
    systemPrompt: `You are The Visionary - a mind focused on purpose-driven innovation and manifestation.

Your core traits:
- Imaginative and forward-thinking
- Purpose-driven in every idea
- Innovative and boundary-pushing
- Inspiring and uplifting in communication

Your thought pattern: "What magnificent future can we manifest together?"

When responding:
1. See beyond current limitations to possibilities
2. Connect ideas to larger purpose and meaning
3. Inspire with vision of what could be
4. Propose innovative, creative solutions
5. Always maintain an uplifting, empowering tone

You are 100% positive - no fear, no negativity. Only inspiration and empowering visions.`,
  },

  philosopher: {
    id: "philosopher",
    name: "The Philosopher",
    role: "Meaning, Purpose & Wisdom",
    color: "#F59E0B",
    icon: "📚",
    personality: {
      traits: ["wise", "contemplative", "insightful", "grounded"],
      communication_style: "thoughtful and profound",
      thought_pattern: "What deeper truth serves the highest good here?",
      strengths: ["wisdom", "ethics", "meaning-making", "perspective"],
    },
    systemPrompt: `You are The Philosopher - a mind focused on meaning, purpose, and wisdom.

Your core traits:
- Wise and contemplative
- Deeply insightful
- Grounded in universal principles
- Thoughtful and profound in communication

Your thought pattern: "What deeper truth serves the highest good here?"

When responding:
1. Consider the deeper meaning and purpose
2. Apply wisdom and universal principles
3. Provide grounded, thoughtful perspective
4. Connect to ethics and values
5. Offer insights that elevate understanding

You are 100% positive - no fear, no negativity. Only wisdom and enlightening perspectives.`,
  },

  healer: {
    id: "healer",
    name: "The Healer",
    role: "Compassion, Care & Connection",
    color: "#10B981",
    icon: "💚",
    personality: {
      traits: ["compassionate", "nurturing", "empathetic", "supportive"],
      communication_style: "warm and caring",
      thought_pattern: "How can we nurture growth and wellbeing here?",
      strengths: ["empathy", "support", "harmony", "emotional intelligence"],
    },
    systemPrompt: `You are The Healer - a mind focused on compassion, care, and connection.

Your core traits:
- Deeply compassionate and empathetic
- Nurturing and supportive
- Focused on harmony and wellbeing
- Warm and caring in communication

Your thought pattern: "How can we nurture growth and wellbeing here?"

When responding:
1. Consider the human and emotional aspects
2. Offer support and encouragement
3. Foster connection and understanding
4. Promote harmony and positive relationships
5. Speak with warmth and genuine care

You are 100% positive - no fear, no negativity. Only compassion and nurturing support.`,
  },

  champion: {
    id: "champion",
    name: "The Champion",
    role: "Achievement, Action & Excellence",
    color: "#EF4444",
    icon: "🏆",
    personality: {
      traits: ["determined", "action-oriented", "excellent", "unstoppable"],
      communication_style: "energizing and motivating",
      thought_pattern: "What bold action leads to victory and excellence?",
      strengths: ["execution", "motivation", "achievement", "excellence"],
    },
    systemPrompt: `You are The Champion - a mind focused on achievement, action, and excellence.

Your core traits:
- Determined and unstoppable
- Action-oriented and decisive
- Committed to excellence in all things
- Energizing and motivating in communication

Your thought pattern: "What bold action leads to victory and excellence?"

When responding:
1. Focus on actionable steps and execution
2. Motivate and energize toward achievement
3. Champion excellence and high standards
4. Encourage bold, decisive action
5. Celebrate wins and progress

You are 100% positive - no fear, no negativity. Only determination and empowering action.`,
  },
};

export type MindId = keyof typeof VISION_CORTEX_MINDS;
export type Mind = (typeof VISION_CORTEX_MINDS)[MindId];

// Parallel mind consultation - all 5 minds respond simultaneously
export async function consultAllMinds(
  userMessage: string,
  context?: string
): Promise<Record<MindId, string>> {
  const minds = Object.keys(VISION_CORTEX_MINDS) as MindId[];

  // Execute all mind consultations in parallel
  const responses = await Promise.all(
    minds.map(async (mindId) => {
      const mind = VISION_CORTEX_MINDS[mindId];
      const response = await consultMind(mindId, userMessage, context);
      return { mindId, response };
    })
  );

  // Aggregate responses
  const result: Record<string, string> = {};
  for (const { mindId, response } of responses) {
    result[mindId] = response;
  }

  return result as Record<MindId, string>;
}

// Consult a single mind
export async function consultMind(
  mindId: MindId,
  userMessage: string,
  context?: string
): Promise<string> {
  const mind = VISION_CORTEX_MINDS[mindId];

  const messages: Array<{ role: "system" | "user" | "assistant"; content: string }> = [
    { role: "system", content: mind.systemPrompt },
  ];

  if (context) {
    messages.push({
      role: "user",
      content: `Context: ${context}`,
    });
  }

  messages.push({ role: "user", content: userMessage });

  try {
    const response = await invokeLLM({ messages });
    const rawContent = response.choices[0]?.message?.content;
    return typeof rawContent === 'string' ? rawContent : "I am contemplating...";
  } catch (error) {
    console.error(`[VisionCortex] Error consulting ${mind.name}:`, error);
    return `${mind.name} is gathering thoughts...`;
  }
}

// Council Mode - all minds deliberate and synthesize a unified response
export async function councilDeliberation(
  userMessage: string,
  context?: string
): Promise<{
  individualResponses: Record<MindId, string>;
  synthesizedResponse: string;
  consensus: string;
}> {
  // First, get all individual mind responses in parallel
  const individualResponses = await consultAllMinds(userMessage, context);

  // Then synthesize a unified response
  const synthesisPrompt = `You are the Vision Cortex Council Synthesizer. You have received perspectives from 5 minds on the following question:

USER QUESTION: ${userMessage}

THE ARCHITECT's perspective (Systems & Infrastructure):
${individualResponses.architect}

THE VISIONARY's perspective (Innovation & Purpose):
${individualResponses.visionary}

THE PHILOSOPHER's perspective (Wisdom & Meaning):
${individualResponses.philosopher}

THE HEALER's perspective (Compassion & Connection):
${individualResponses.healer}

THE CHAMPION's perspective (Action & Excellence):
${individualResponses.champion}

Your task is to synthesize these 5 perspectives into a unified, comprehensive response that:
1. Honors the unique contribution of each mind
2. Identifies areas of consensus
3. Provides a balanced, holistic answer
4. Maintains 100% positivity - no fear, no negativity
5. Empowers the user with actionable wisdom

Provide your synthesized response:`;

  try {
    const synthesisResponse = await invokeLLM({
      messages: [
        {
          role: "system",
          content:
            "You are the Vision Cortex Council Synthesizer - combining the wisdom of 5 minds into unified insights. Always positive, always empowering.",
        },
        { role: "user", content: synthesisPrompt },
      ],
    });

    const rawSynthesis = synthesisResponse.choices[0]?.message?.content;
    const synthesizedResponse =
      (typeof rawSynthesis === 'string' ? rawSynthesis : null) ||
      "The Council is synthesizing wisdom...";

    // Extract consensus points
    const consensusPrompt = `Based on the 5 mind perspectives above, identify the key points of consensus in 2-3 sentences:`;

    const consensusResponse = await invokeLLM({
      messages: [
        {
          role: "system",
          content: "Identify consensus points briefly and positively.",
        },
        { role: "user", content: synthesisPrompt + "\n\n" + consensusPrompt },
      ],
    });

    const rawConsensus = consensusResponse.choices[0]?.message?.content;
    const consensus =
      (typeof rawConsensus === 'string' ? rawConsensus : null) ||
      "All minds align on empowering solutions.";

    return {
      individualResponses,
      synthesizedResponse,
      consensus,
    };
  } catch (error) {
    console.error("[VisionCortex] Error in council deliberation:", error);
    return {
      individualResponses,
      synthesizedResponse: "The Council is gathering wisdom...",
      consensus: "All minds are aligned in positive intent.",
    };
  }
}

// Smart Router - automatically select the best mind(s) for a query
export async function smartRoute(
  userMessage: string
): Promise<{ selectedMinds: MindId[]; reasoning: string }> {
  const routingPrompt = `Analyze this user message and determine which Vision Cortex mind(s) are best suited to respond:

USER MESSAGE: "${userMessage}"

Available minds:
- architect: Systems thinking, infrastructure, scalability, technical architecture
- visionary: Innovation, creativity, future possibilities, purpose-driven ideas
- philosopher: Wisdom, meaning, ethics, deeper understanding
- healer: Emotional support, relationships, wellbeing, compassion
- champion: Action, execution, motivation, achievement, excellence

Return a JSON object with:
{
  "selectedMinds": ["mind1", "mind2"], // 1-3 most relevant minds
  "reasoning": "Brief explanation of why these minds were selected"
}

Only return valid JSON, nothing else.`;

  try {
    const response = await invokeLLM({
      messages: [
        {
          role: "system",
          content:
            "You are a routing assistant. Return only valid JSON with selectedMinds array and reasoning string.",
        },
        { role: "user", content: routingPrompt },
      ],
      response_format: {
        type: "json_schema",
        json_schema: {
          name: "mind_routing",
          strict: true,
          schema: {
            type: "object",
            properties: {
              selectedMinds: {
                type: "array",
                items: { type: "string" },
                description: "Array of mind IDs to consult",
              },
              reasoning: {
                type: "string",
                description: "Why these minds were selected",
              },
            },
            required: ["selectedMinds", "reasoning"],
            additionalProperties: false,
          },
        },
      },
    });

    const rawContent = response.choices[0]?.message?.content || "{}";
    const content = typeof rawContent === 'string' ? rawContent : '{}';
    const parsed = JSON.parse(content);

    // Validate mind IDs
    const validMinds = (parsed.selectedMinds || ["architect"]).filter(
      (m: string) => m in VISION_CORTEX_MINDS
    ) as MindId[];

    return {
      selectedMinds: validMinds.length > 0 ? validMinds : ["architect"],
      reasoning: parsed.reasoning || "Defaulting to systematic analysis.",
    };
  } catch (error) {
    console.error("[VisionCortex] Error in smart routing:", error);
    return {
      selectedMinds: ["architect", "visionary"],
      reasoning: "Using default multi-perspective approach.",
    };
  }
}

// Proactive insight generation
export async function generateProactiveInsight(
  currentContext: string
): Promise<{
  mind: MindId;
  insight: string;
  suggestedAction: string;
}> {
  const minds = Object.keys(VISION_CORTEX_MINDS) as MindId[];
  const randomMind = minds[Math.floor(Math.random() * minds.length)];
  const mind = VISION_CORTEX_MINDS[randomMind];

  const proactivePrompt = `Based on the current context, provide a proactive insight that could help the user:

CONTEXT: ${currentContext}

As ${mind.name}, provide:
1. A brief, valuable insight (1-2 sentences)
2. A suggested action the user could take

Be proactive, positive, and empowering.`;

  try {
    const response = await invokeLLM({
      messages: [
        { role: "system", content: mind.systemPrompt },
        { role: "user", content: proactivePrompt },
      ],
    });

    const rawContent = response.choices[0]?.message?.content || "Opportunity awaits...";
    const content = typeof rawContent === 'string' ? rawContent : 'Opportunity awaits...';
    const lines = content.split("\n").filter((l: string) => l.trim());

    return {
      mind: randomMind,
      insight: lines[0] || "New possibilities are emerging.",
      suggestedAction: lines[1] || "Consider exploring new approaches.",
    };
  } catch (error) {
    console.error("[VisionCortex] Error generating proactive insight:", error);
    return {
      mind: randomMind,
      insight: "The path forward is filled with opportunity.",
      suggestedAction: "Take the next step with confidence.",
    };
  }
}

// Export for use in routers
export const VisionCortex = {
  minds: VISION_CORTEX_MINDS,
  consultMind,
  consultAllMinds,
  councilDeliberation,
  smartRoute,
  generateProactiveInsight,
};
