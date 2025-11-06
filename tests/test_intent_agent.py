"""Tests for intent agent."""
import pytest
from src.agents.intent_agent import IntentAgent


def test_intent_parsing():
    config = {
        "llm": {"model": "gpt-4", "temperature": 0.0}
    }
    agent = IntentAgent(config)
    
    # Mock test - replace with actual test
    assert agent is not None
