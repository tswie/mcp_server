import os
import instructor
from pydantic import BaseModel
from atomic_agents import AtomicAgent, AgentConfig, BaseIOSchema
from atomic_agents.context import ChatHistory
from typing import List


class JiraTicket(BaseIOSchema):
    """
    Data class for a Jira ticket.
    """
    summary: str
    description: str


class Plan(BaseIOSchema):
    """
    Data class for a plan.
    """
    steps: List[str]


# Initialize client
def initialize_gemini_agent(input_schema: BaseIOSchema, output_schema: BaseIOSchema, system_prompt: str):
    """
    Initializes a Gemini agent with the given input and output schemas.
    Arguments:
        input_schema (BaseIOSchema): The input schema for the agent.
        output_schema (BaseIOSchema): The output schema for the agent.

    Returns:
        AtomicAgent: The initialized Gemini agent.
    """
    gemini_client = instructor.from_provider(
        model="google/gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY"),
    )

    agent = AtomicAgent[input_schema, output_schema](
        config=AgentConfig(
            client=gemini_client,
            model="gemini-2.5-flash",
            system_prompt_generator=system_prompt,
            history=ChatHistory(),
        )
    )
    return agent
