"""Service for extracting todos from emails using AI"""
import litellm
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import os

from email_reader import Email, create_gmail_reader_from_env
from app.models.todo import ToDoItem


class ToDo(BaseModel):
    """AI model for structured todo extraction"""
    title: str
    description: str
    due_date: str
    priority: str
    status: str
    category: str
    tags: list[str]


class TodoExtractor:
    """Extracts todos from emails using AI"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        """
        Initialize the todo extractor
        
        Args:
            model: The AI model to use (default: gpt-4o-mini)
        """
        self.model = model
        # Set API key from environment if available
        if api_key := os.getenv("OPENAI_API_KEY"):
            os.environ["OPENAI_API_KEY"] = api_key
    
    def extract_todos_from_email(self, email: Email) -> List[ToDoItem]:
        """
        Extract todos from a single email using AI
        
        Args:
            email: Email object to extract todos from
            
        Returns:
            List of ToDoItem objects extracted from the email
        """
        # Prepare the prompt for AI
        system_prompt = """You are a helpful assistant that extracts actionable todos and tasks from emails.
Analyze the email content and identify any tasks, todos, action items, or things that need to be done.
For each todo, extract:
- title: A short, clear title (max 100 characters)
- description: A detailed description of what needs to be done
- due_date: The due date if mentioned (ISO format YYYY-MM-DD), or empty string if not mentioned
- priority: low, medium, or high based on urgency and importance
- status: "pending" for new todos, "completed" only if explicitly stated as done
- category: A category like "work", "personal", "shopping", "meeting", etc.
- tags: Relevant tags/keywords (as a list)

IMPORTANT: You MUST respond with a valid JSON object in this exact format:
{
  "todos": [
    {
      "title": "Todo title",
      "description": "Todo description",
      "due_date": "YYYY-MM-DD or empty string",
      "priority": "low|medium|high",
      "status": "pending|completed",
      "category": "category name",
      "tags": ["tag1", "tag2"]
    }
  ]
}

If the email doesn't contain any actionable todos, return: {"todos": []}
If multiple todos are mentioned, include all of them in the todos array."""

        # Limit body to 2000 chars to avoid token limits
        email_body = email.body[:2000] if len(email.body) > 2000 else email.body
        
        user_prompt = f"""Extract todos from this email:

From: {email.sender}
Subject: {email.subject}
Date: {email.date.strftime('%Y-%m-%d %H:%M:%S')}

Body:
{email_body}

Extract all actionable todos from this email. Return only valid JSON in the format specified."""

        try:
            response = litellm.completion(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                response_format={"type": "json_object"},  # Request JSON response
            )
            
            # Parse the response
            content = response.choices[0].message.content
            import json
            
            # Try to parse as JSON and extract todos
            try:
                data = json.loads(content)
                # Handle different response formats
                if isinstance(data, dict):
                    if "todos" in data:
                        todos_data = data["todos"]
                    elif "todo" in data:
                        todos_data = [data["todo"]]
                    else:
                        # Check if it's a single todo object
                        if "title" in data:
                            todos_data = [data]
                        else:
                            todos_data = []
                elif isinstance(data, list):
                    todos_data = data
                else:
                    todos_data = []
                
                # Convert to ToDoItem objects
                todo_items = []
                for todo_data in todos_data:
                    if isinstance(todo_data, dict) and "title" in todo_data:
                        todo_item = ToDoItem(
                            title=todo_data.get("title", "Untitled"),
                            description=todo_data.get("description", ""),
                            due_date=todo_data.get("due_date") or None,
                            priority=todo_data.get("priority", "medium").lower(),
                            status=todo_data.get("status", "pending").lower(),
                            category=todo_data.get("category", "general"),
                            tags=todo_data.get("tags", []) if isinstance(todo_data.get("tags"), list) else [],
                            source="Gmail",
                            source_id=email.message_id,
                            created_at=email.date
                        )
                        todo_items.append(todo_item)
                
                return todo_items
            except json.JSONDecodeError:
                # If JSON parsing fails, try to parse as a simple response
                print(f"Failed to parse JSON response: {content}")
                return []
                
        except Exception as e:
            print(f"Error extracting todos from email: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def extract_todos_from_emails(self, emails: List[Email]) -> List[ToDoItem]:
        """
        Extract todos from multiple emails
        
        Args:
            emails: List of Email objects
            
        Returns:
            List of ToDoItem objects extracted from all emails
        """
        all_todos = []
        for email in emails:
            todos = self.extract_todos_from_email(email)
            all_todos.extend(todos)
        return all_todos
    
    def fetch_and_extract_todos(self, limit: int = 5) -> tuple[List[ToDoItem], int]:
        """
        Fetch new emails from checkpoint and extract todos
        
        Args:
            limit: Maximum number of emails to fetch
            
        Returns:
            Tuple of (list of todos, number of emails processed)
        """
        todos = []
        emails_processed = 0
        
        try:
            # Create Gmail reader
            reader = create_gmail_reader_from_env(checkpoint_file="gmail_checkpoint.txt")
            
            # Use context manager for automatic connection/disconnection
            with reader:
                # Read new emails
                emails = reader.read_new_emails(limit=limit)
                emails_processed = len(emails)
                
                # Extract todos from emails
                todos = self.extract_todos_from_emails(emails)
                
        except Exception as e:
            print(f"Error fetching and extracting todos: {e}")
            import traceback
            traceback.print_exc()
        
        return todos, emails_processed

