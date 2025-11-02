from fastapi import APIRouter, HTTPException, Query
from app.models.todo import ToDoRequest, ToDoResponse
from app.services.todo_extractor import TodoExtractor

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("", response_model=ToDoResponse)
async def get_todos(
    limit: int = Query(default=10, ge=1, le=50, description="Maximum number of emails to process"),
    fetch_new: bool = Query(default=True, description="Whether to fetch new emails or return cached todos")
) -> ToDoResponse:
    """
    Get todos - fetches latest emails from checkpoint and extracts todos
    
    Args:
        limit: Maximum number of emails to process
        fetch_new: Whether to fetch new emails (default: True)
        
    Returns:
        ToDoResponse with extracted todos and status
    """
    try:
        extractor = TodoExtractor()
        todos, emails_processed = extractor.fetch_and_extract_todos(limit=limit)
        
        return ToDoResponse(
            success=True,
            todos=todos,
            emails_processed=emails_processed,
            message=f"Successfully extracted {len(todos)} todos from {emails_processed} emails" if todos else f"Processed {emails_processed} emails but no todos were found"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching todos: {str(e)}"
        )


@router.post("/fetch-from-emails", response_model=ToDoResponse)
async def fetch_todos_from_emails(request: ToDoRequest) -> ToDoResponse:
    """
    Fetch latest emails from checkpoint and extract todos from them
    
    Args:
        request: ToDoRequest containing limit parameter
        
    Returns:
        ToDoResponse with extracted todos and status
    """
    try:
        extractor = TodoExtractor()
        todos, emails_processed = extractor.fetch_and_extract_todos(limit=request.limit)
        
        return ToDoResponse(
            success=True,
            todos=todos,
            emails_processed=emails_processed,
            message=f"Successfully extracted {len(todos)} todos from {emails_processed} emails" if todos else f"Processed {emails_processed} emails but no todos were found"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching todos from emails: {str(e)}"
        )

