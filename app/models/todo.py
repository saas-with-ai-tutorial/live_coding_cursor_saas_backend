from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ToDoRequest(BaseModel):
    """Request model for creating todos from emails"""
    limit: int = Field(default=5, ge=1, le=20, description="Maximum number of emails to process")
    
    class Config:
        json_schema_extra = {
            "example": {
                "limit": 5
            }
        }


class ToDoItem(BaseModel):
    """Individual todo item extracted from email"""
    title: str = Field(description="Short title of the todo")
    description: str = Field(description="Detailed description of the todo")
    due_date: Optional[str] = Field(default=None, description="Due date if mentioned in email (ISO format)")
    priority: str = Field(default="medium", description="Priority: low, medium, or high")
    status: str = Field(default="pending", description="Status: pending or completed")
    category: str = Field(default="general", description="Category of the todo")
    tags: List[str] = Field(default_factory=list, description="Tags associated with the todo")
    source: str = Field(default="Gmail", description="Source of the todo (e.g., Gmail)")
    source_id: Optional[str] = Field(default=None, description="ID of the source email/message")
    created_at: Optional[datetime] = Field(default=None, description="When the todo was created")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Review quarterly report",
                "description": "Need to review the Q4 quarterly report and provide feedback",
                "due_date": "2024-12-31",
                "priority": "high",
                "status": "pending",
                "category": "work",
                "tags": ["report", "review"],
                "source": "Gmail",
                "source_id": "12345",
                "created_at": "2024-01-15T10:30:00Z"
            }
        }


class ToDoResponse(BaseModel):
    """Response model for todo extraction from emails"""
    success: bool = Field(description="Whether the operation was successful")
    todos: List[ToDoItem] = Field(default_factory=list, description="List of todos extracted from emails")
    emails_processed: int = Field(default=0, description="Number of emails processed")
    message: str = Field(default="", description="Status message")
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "todos": [],
                "emails_processed": 3,
                "message": "Successfully extracted 5 todos from 3 emails"
            }
        }

