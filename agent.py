```python
import json
from config import AGENT_NAME, SYSTEM_INSTRUCTION, call_model_api
from tools import (
    add_task,
    list_tasks,
    complete_task,
    save_note,
    search_notes,
    get_current_time,
)

MAX_STEPS = 5
MAX_HISTORY_MESSAGES = 10
CONVERSATION_HISTORY: dict[str, list[dict]] = {}

TOOL_SCHEMAS = [
    {
        "name": "add_task",
        "description": "Adds a new task to the user's task list.",
        "parameters": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "The title or description of the task."
                }
            },
            "required": ["title"]
        }
    },
    {
        "name": "list_tasks",
        "description": "Lists all tasks currently stored in the user's task list.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "complete_task",
        "description": "Marks a task as completed using its unique integer ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "integer",
                    "description": "The numeric ID of the task to complete."
                }
            },
            "required": ["task_id"]
        }
    },
    {
        "name": "save_note",
        "description": "Saves a new personal note for the user.",
        "parameters": {
            "type": "object",
            "properties": {
                "content": {
                    "type": "string",
                    "description": "The text content of the note to save."
                }
            },
            "required": ["content"]
        }
    },
    {
        "name": "search_notes",
        "description": "Searches the user's saved notes by keyword, or returns all notes if query is empty.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The keyword
