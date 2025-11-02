import imaplib
import email
from email.header import decode_header
from typing import List, Optional
import os
from datetime import datetime

from .base import EmailReaderBase, Email


class GmailReader(EmailReaderBase):
    """Gmail email reader using IMAP with Google App Password authentication"""
    
    IMAP_SERVER = "imap.gmail.com"
    IMAP_PORT = 993
    
    def __init__(self, email_address: str, app_password: str, checkpoint_file: str = "gmail_checkpoint.txt"):
        """
        Initialize Gmail reader
        
        Args:
            email_address: Gmail address
            app_password: Google App Password (16-character password)
            checkpoint_file: Path to checkpoint file
        """
        super().__init__(checkpoint_file)
        self.email_address = email_address
        self.app_password = app_password
        self.mail: Optional[imaplib.IMAP4_SSL] = None
    
    def connect(self) -> bool:
        """
        Connect to Gmail IMAP server
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            self.mail = imaplib.IMAP4_SSL(self.IMAP_SERVER, self.IMAP_PORT)
            self.mail.login(self.email_address, self.app_password)
            self.mail.select('inbox')
            return True
        except Exception as e:
            print(f"Failed to connect to Gmail: {e}")
            return False
    
    def _decode_mime_words(self, s: str) -> str:
        """Decode MIME encoded words in email headers"""
        decoded_words = decode_header(s)
        decoded_string = ""
        for word, encoding in decoded_words:
            if isinstance(word, bytes):
                if encoding:
                    decoded_string += word.decode(encoding)
                else:
                    decoded_string += word.decode('utf-8', errors='ignore')
            else:
                decoded_string += word
        return decoded_string
    
    def _parse_email(self, msg_id: str, msg_data: bytes) -> Optional[Email]:
        """
        Parse raw email data into Email object
        
        Args:
            msg_id: Email message ID
            msg_data: Raw email data
            
        Returns:
            Email object or None if parsing fails
        """
        try:
            msg = email.message_from_bytes(msg_data)
            
            # Extract subject
            subject = self._decode_mime_words(msg["Subject"] or "No Subject")
            
            # Extract sender
            sender = self._decode_mime_words(msg["From"] or "Unknown")
            
            # Extract date
            date_str = msg["Date"]
            try:
                date_tuple = email.utils.parsedate_tz(date_str)
                if date_tuple:
                    date = datetime.fromtimestamp(email.utils.mktime_tz(date_tuple))
                else:
                    date = datetime.now()
            except:
                date = datetime.now()
            
            # Extract body
            body = ""
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition"))
                    
                    # Skip attachments
                    if "attachment" in content_disposition:
                        continue
                    
                    # Get text/plain or text/html body
                    if content_type == "text/plain":
                        try:
                            body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                            break
                        except:
                            pass
                    elif content_type == "text/html" and not body:
                        try:
                            body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                        except:
                            pass
            else:
                # Not multipart
                content_type = msg.get_content_type()
                if content_type == "text/plain" or content_type == "text/html":
                    try:
                        body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
                    except:
                        pass
            
            return Email(
                message_id=msg_id,
                subject=subject,
                sender=sender,
                body=body,
                date=date,
                raw_data={"Message-Id": msg.get("Message-ID", "")}
            )
        except Exception as e:
            print(f"Failed to parse email {msg_id}: {e}")
            return None
    
    def read_new_emails(self, limit: int = 5) -> List[Email]:
        """
        Read new emails that haven't been processed yet
        
        Args:
            limit: Maximum number of emails to read (default: 5)
            
        Returns:
            List of Email objects
        """
        if not self.mail:
            raise ConnectionError("Not connected to email server. Call connect() first.")
        
        emails: List[Email] = []
        
        try:
            # Get checkpoint (last processed email ID)
            last_msg_id = self.get_checkpoint()
            
            # Search for emails - get the most recent ones first
            # Search for all emails in inbox, sorted by date (newest first)
            status, messages = self.mail.search(None, 'ALL')
            if status != 'OK':
                print("Failed to search emails")
                return emails
            
            # Get list of email IDs (newest first)
            email_ids = messages[0].split()
            email_ids.reverse()  # Reverse to get newest first
            
            # If we have a checkpoint, find its position and read from there
            start_index = 0
            if last_msg_id:
                # Find the checkpoint email ID in the list
                try:
                    # The checkpoint stores the sequence number, not the message ID
                    # So we'll use sequence numbers instead
                    checkpoint_seq = int(last_msg_id) if last_msg_id.isdigit() else None
                    if checkpoint_seq:
                        # Find the index of the checkpoint
                        for idx, email_id in enumerate(email_ids):
                            if int(email_id.decode()) == checkpoint_seq:
                                start_index = idx + 1
                                break
                except:
                    pass
            
            # Read up to 'limit' emails starting from start_index
            processed_count = 0
            latest_seq = None
            
            for email_id in email_ids[start_index:]:
                if processed_count >= limit:
                    break
                
                # Fetch the email
                status, msg_data = self.mail.fetch(email_id, '(RFC822)')
                if status != 'OK':
                    continue
                
                # Parse the email
                email_obj = self._parse_email(email_id.decode(), msg_data[0][1])
                if email_obj:
                    emails.append(email_obj)
                    processed_count += 1
                    latest_seq = email_id.decode()  # Store the sequence number
            
            # Save checkpoint if we processed any emails
            if latest_seq:
                self.save_checkpoint(latest_seq)
            
        except Exception as e:
            print(f"Error reading emails: {e}")
        
        return emails
    
    def disconnect(self):
        """Disconnect from Gmail IMAP server"""
        if self.mail:
            try:
                self.mail.close()
                self.mail.logout()
            except:
                pass
            finally:
                self.mail = None


def create_gmail_reader_from_env(checkpoint_file: str = "gmail_checkpoint.txt") -> GmailReader:
    """
    Create a GmailReader instance from environment variables
    
    Args:
        checkpoint_file: Path to checkpoint file
        
    Returns:
        GmailReader instance
    """
    email_address = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")
    
    if not email_address:
        raise ValueError("GMAIL_ADDRESS environment variable is not set")
    if not app_password:
        raise ValueError("GMAIL_APP_PASSWORD environment variable is not set")
    
    return GmailReader(email_address, app_password, checkpoint_file)

