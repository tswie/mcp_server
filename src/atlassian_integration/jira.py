"""
This file provides a number of utilities for interacting with Atlassian's Jira API.

The main entry point is the `generate_jira_connection` function, which creates a Jira object from a config file.

The Jira object is then used to interact with the Jira API.

"""
import json
import os
from atlassian import Jira
from typing import List


def get_jira_project_by_name(jira: Jira, project_name: str):
    """
    Returns the Jira project object with the given name.
    Arguments:
        jira (Jira): The Jira object to use.
        project_name (str): The name of the project to search for.

    Returns:
        dict: The Jira project object with the given name.
        None: If no project is found with the given name.
    """
    projects = jira.projects()
    for project in projects:
        if project["name"] == project_name:
            return project
    return None


def filter_jira_tickets_by_tags(jira: Jira, tickets: List[dict], tag_names: List[str]):
    """
    Filters a list of Jira tickets by a given tag name.
    Arguments:
        tickets (List[dict]): The list of Jira tickets to filter.
        tag_name (str): The name of the tag to filter by.

    Returns:
        Generator[dict]: A generator of Jira tickets that have the given tag.
    """
    return_tickets = []
    for ticket_id in tickets:
        ticket = jira.get_issue(ticket_id)
        if all(tag_name in ticket["fields"]["labels"] for tag_name in tag_names):
            return_tickets.append(ticket)
    return return_tickets


def get_all_active_jira_tickets(jira: Jira, project_id: str):
    """
    Returns all active Jira tickets for a given project.
    Arguments:
        jira (Jira): The Jira object to use.
        project_id (str): The ID of the project to get tickets for.

    Returns:
        List[dict]: A list of Jira tickets for the given project.
    """
    return jira.get_project_issuekey_all(project_id)


def get_all_jira_tickets_by_sprint(jira: Jira, project_id: str, sprint_id: str):
    """
    Returns all Jira tickets for a given sprint in a project.
    Arguments:
        jira (Jira): The Jira object to use.
        project_id (str): The ID of the project to get tickets for.
        sprint_id (str): The ID of the sprint to get tickets for.

    Returns:
        List[dict]: A list of Jira tickets for the given sprint in the given project.
    """
    project = get_jira_project_by_name(jira, project_id)
    if project is None:
        raise ValueError(f"Project {project_id} not found")
    issues = jira.get_project_issuekey_all(project["key"])
    for issue in issues:
        if issue["fields"]["sprint"]["id"] == sprint_id:
            yield issue


def generate_jira_connection(path: str) -> Jira:
    """
    Creates a Jira object from a config file. File is assumed to be a JSON file with the following structure:
    {
        "url": "https://your-jira-instance.atlassian.net",
        "username": "your_username",
        "password": "your_password"
    }

    Later on, we'll look at using other authentication methods.

    Args:
        path (str): The path to the config file.

    Returns:
        Jira: A Jira object that can be used to interact with the Jira API.
    """
    with open(path, "rb") as f:
        jira_config = json.load(f)

    return Jira(
        url=jira_config["atlassian_url"],
        username=jira_config["username"],
        password=os.getenv("JIRA_API_KEY")
    )
