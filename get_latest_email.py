#!/usr/bin/env python3
"""Get and display the latest email from inbox"""

import os
from dotenv import load_dotenv
from email_reader import create_gmail_reader_from_env

# Load environment variables
load_dotenv()


def get_latest_email():
    """Get the latest email from inbox"""
    try:
        # Create Gmail reader from environment variables
        reader = create_gmail_reader_from_env(checkpoint_file="temp_checkpoint.txt")
        
        # Use context manager for automatic connection/disconnection
        with reader:
            # Read just the latest email
            emails = reader.read_new_emails(limit=1)
            
            if len(emails) == 0:
                print("No emails found in inbox")
                return
            
            email = emails[0]
            
            print("=" * 70)
            print("📧 LATEST EMAIL")
            print("=" * 70)
            print(f"\nFrom:    {email.sender}")
            print(f"To:      {reader.email_address}")
            print(f"Date:    {email.date.strftime('%A, %B %d, %Y at %I:%M %p')}")
            print(f"Subject: {email.subject}")
            print("\n" + "-" * 70)
            print("BODY:")
            print("-" * 70)
            print(email.body)
            print("\n" + "=" * 70)
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    get_latest_email()

