from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Email:
    """Represents an email message"""
    message_id: str
    subject: str
    sender: str
    body: str
    date: datetime
    raw_data: Optional[Dict] = None  # Store any additional raw email data


class EmailReaderBase(ABC):
    """Base class for email readers"""
    
    def __init__(self, checkpoint_file: str = "email_checkpoint.txt"):
        """
        Initialize the email reader
        
        Args:
            checkpoint_file: Path to the checkpoint file for tracking read emails
        """
        self.checkpoint_file = checkpoint_file
    
    @abstractmethod
    def connect(self) -> bool:
        """
        Connect to the email server
        
        Returns:
            True if connection successful, False otherwise
        """
        pass
    
    @abstractmethod
    def read_new_emails(self, limit: int = 5) -> List[Email]:
        """
        Read new emails that haven't been read yet
        
        Args:
            limit: Maximum number of emails to read (default: 5)
            
        Returns:
            List of Email objects
        """
        pass
    
    @abstractmethod
    def disconnect(self):
        """Disconnect from the email server"""
        pass
    
    def get_checkpoint(self) -> Optional[str]:
        """
        Get the last processed email ID from checkpoint file
        
        Returns:
            Last processed email ID, or None if no checkpoint exists
        """
        try:
            with open(self.checkpoint_file, 'r') as f:
                return f.read().strip() or None
        except FileNotFoundError:
            return None
    
    def save_checkpoint(self, email_id: str):
        """
        Save the last processed email ID to checkpoint file
        
        Args:
            email_id: The email ID to save as checkpoint
        """
        with open(self.checkpoint_file, 'w') as f:
            f.write(email_id)
    
    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()

