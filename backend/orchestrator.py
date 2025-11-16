"""Multi-agent orchestrator with automatic failover between cloud-based LLM agents."""

import asyncio
import logging
from typing import Optional, List

try:
    # Try relative imports first (when used as package)
    from .agents.gemini_agent import GeminiAgent
    from .agents.groq_agent import GroqAgent
    from .agents.openrouter_agent import OpenRouterAgent
except ImportError:
    # Fall back to absolute imports (when running directly)
    from agents.gemini_agent import GeminiAgent
    from agents.groq_agent import GroqAgent
    from agents.openrouter_agent import OpenRouterAgent

logger = logging.getLogger(__name__)


class MultiAgentOrchestrator:
    """Orchestrates multiple cloud-based LLM agents with automatic failover."""
    
    def __init__(self):
        """Initialize orchestrator with three cloud-based agents in priority order."""
        # Initialize agents in priority order: Gemini → Groq → OpenRouter
        self.agents: List[tuple] = [
            ("Gemini", GeminiAgent()),
            ("Groq", GroqAgent()),
            ("OpenRouter", OpenRouterAgent())
        ]
        
        logger.info("Multi-agent orchestrator initialized with agents: Gemini, Groq, OpenRouter")
    
    async def process(self, prompt: str) -> str:
        """
        Process a prompt through agents with automatic failover.
        
        Tries agents in priority order:
        1. Gemini
        2. Groq
        3. OpenRouter
        
        If an agent fails (returns None or raises exception), automatically
        tries the next agent until one succeeds.
        
        Args:
            prompt: User input prompt
            
        Returns:
            Generated output from the first successful agent, or error message
            if all agents fail
        """
        logger.info(f"Processing prompt (length: {len(prompt)})")
        
        # Try each agent in priority order until one succeeds
        for agent_name, agent in self.agents:
            try:
                logger.info(f"Attempting {agent_name} agent...")
                
                # Process with current agent
                result = await agent.process(prompt)
                
                if result is not None and result.strip():
                    logger.info(f"{agent_name} agent succeeded (response length: {len(result)})")
                    return result
                else:
                    logger.warning(f"{agent_name} agent returned None or empty result, trying next agent...")
                    continue
                    
            except Exception as e:
                logger.error(f"{agent_name} agent failed with exception: {str(e)}", exc_info=True)
                # Continue to next agent
                continue
        
        # If all agents failed
        error_message = (
            "Error: All agents failed to process the prompt. "
            "Please check your API keys in the .env file and ensure they are valid. "
            "Tried agents: Gemini → Groq → OpenRouter"
        )
        logger.error(error_message)
        return error_message
