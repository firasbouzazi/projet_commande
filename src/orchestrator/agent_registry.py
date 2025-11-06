"""Agent factory for creating and managing agents."""
from src.agents.intent_agent import IntentAgent
from src.agents.retriever_agent import RetrieverAgent
from src.agents.sql_agent import SQLAgent
from src.agents.validator_agent import ValidatorAgent
from src.agents.composer_agent import ComposerAgent


class AgentRegistry:
    def __init__(self, config: dict):
        self.config = config
        self._agents = {}
        self._initialize_agents()
    
    def _initialize_agents(self):
        self._agents = {
            "intent": IntentAgent(self.config),
            "retriever": RetrieverAgent(self.config),
            "sql": SQLAgent(self.config),
            "validator": ValidatorAgent(self.config),
            "composer": ComposerAgent(self.config)
        }
    
    def get_agent(self, name: str):
        return self._agents.get(name)
