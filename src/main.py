"""
Main file for interacting with the MCP server.

For now, serves to organize various components together and needs to be invoked manually.
MVP Requirements:
 - Read Jira ticket
 - Generate summary of problem, lay out next steps
 - Use tools to pull the code base and read over the README.
  - Use tools to read over the code base (figure out how to generate the indexing)
"""
import argparse
from atlassian_integration import generate_jira_connection, get_all_active_jira_tickets, filter_jira_tickets_by_tags
from atlassian import Jira
from mcp_interface import initialize_gemini_agent, Plan, JiraTicket
from atomic_agents import BasicChatInputSchema, BasicChatOutputSchema
from atomic_agents.context import SystemPromptGenerator, ChatHistory


def work_on_ticket(jira: Jira, ticket: dict):
    """
    Works on a Jira ticket.
    Arguments:
        jira (Jira): The Jira object to use.
        ticket (dict): The ticket to work on.
    """
    print(f"Working on ticket {ticket['key']}")
    summary = ticket["fields"]["summary"]
    description = ticket["fields"]["description"]
    print(f"Summary: {summary}")
    print(f"Description: {description}")
    system_prompt = SystemPromptGenerator(
      background=["You are a helpful assistant that can help plan out how to complete a given ticket. You will be given a summary of the ticket and a description of the ticket."],
      steps=[
        "Read the summary and description of the ticket.",
        "Explain what you think the issue is.",
        "Plan out the steps to complete the ticket. You have shell access to the system and can use the tools provided to you to complete the ticket."],
      output_instructions=["Output the steps to complete the ticket in the proper JSON schema."],
      context_providers={},
    )
    agent = initialize_gemini_agent(JiraTicket, Plan, system_prompt)
    response = agent.run(JiraTicket(summary=summary, description=description))
    print(response)
    for step in response.steps:
        run_step(step)


def run_step(step: str):
    """
    Runs a step in the plan.
    Arguments:
        step (str): The step to run.
    """
    print(f"Running step: {step}")
    system_prompt = SystemPromptGenerator(
        background=["You are a helpful assistant that can help plan out how to complete a given ticket. You will be given a step in the plan and you will need to run the step."],
        steps=[step],
        output_instructions=["Output the result of the step in the proper JSON schema."],
        context_providers={},
    )
    agent = initialize_gemini_agent(BasicChatInputSchema, BasicChatOutputSchema, system_prompt)

def run_ticket_agent():
    """
    Runs the ticket agent.
    """
    # Get the Jira connection. For now, hardcoded values for connecting.
    jira = generate_jira_connection("./config/tomasz_config.json")

    # For now, this logic will iterate over all projects, of which we have one.
    projects = jira.projects()
    for project in projects:
        print(project)
        tickets = get_all_active_jira_tickets(jira, project["id"])
        ai_tickets = filter_jira_tickets_by_tags(jira, tickets, ["AI_Task"])
        if (ai_tickets):
            print(f"Found {len(ai_tickets)} AI tickets for project {project['name']}")
            for ticket in ai_tickets:
                work_on_ticket(jira, ticket)
        else:
            print(f"No AI tickets found for project {project['name']}")

if __name__ == "__main__":
    # parser = argparse.ArgumentParser()
    # parser.add_argument("--ticket_id", type=str, required=True)
    # args = parser.parse_args()
    run_ticket_agent()
    # ticket_id = args.ticket_id
    # print(f"Ticket ID: {ticket_id}")