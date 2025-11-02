#!/usr/bin/env python3
"""Test script for Gmail email reader"""

import os
from dotenv import load_dotenv
from email_reader import create_gmail_reader_from_env

# Load environment variables
load_dotenv()


def test_email_reader():
    """Test the Gmail email reader"""
    print("=" * 60)
    print("Testing Gmail Email Reader")
    print("=" * 60)
    
    # Check if environment variables are set
    email_address = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")
    
    if not email_address:
        print("❌ ERROR: GMAIL_ADDRESS not set in .env file")
        return False
    
    if not app_password:
        print("❌ ERROR: GMAIL_APP_PASSWORD not set in .env file")
        return False
    
    print(f"✓ Email address found: {email_address}")
    print(f"✓ App password found: {'*' * len(app_password)}")
    print()
    
    try:
        # Create Gmail reader from environment variables
        print("Creating Gmail reader...")
        reader = create_gmail_reader_from_env()
        
        # Use context manager for automatic connection/disconnection
        print("Connecting to Gmail...")
        with reader:
            if not reader.mail:
                print("❌ Failed to establish connection")
                return False
            
            print("✓ Connected successfully!")
            print()
            
            # Read the most recent 5 emails (or from checkpoint if exists)
            print("Reading new emails...")
            emails = reader.read_new_emails(limit=5)
            
            print(f"\n{'=' * 60}")
            print(f"Found {len(emails)} new email(s):")
            print("=" * 60)
            
            if len(emails) == 0:
                print("\nNo new emails to display (or all emails already processed)")
                print("If this is your first run, try checking:")
                print("  1. You have emails in your inbox")
                print("  2. The checkpoint file doesn't exist (delete gmail_checkpoint.txt if needed)")
            else:
                for i, email in enumerate(emails, 1):
                    print(f"\n📧 Email {i}:")
                    print(f"   Subject: {email.subject}")
                    print(f"   From: {email.sender}")
                    print(f"   Date: {email.date.strftime('%Y-%m-%d %H:%M:%S')}")
                    print(f"   Message ID: {email.message_id}")
                    body_preview = email.body[:150].replace('\n', ' ').strip()
                    if len(email.body) > 150:
                        body_preview += "..."
                    print(f"   Body preview: {body_preview}")
            
            print()
            print("✓ Checkpoint saved successfully")
            print("=" * 60)
            print("✅ Test completed successfully!")
            
    except ValueError as e:
        print(f"\n❌ Configuration error: {e}")
        print("Please make sure GMAIL_ADDRESS and GMAIL_APP_PASSWORD are set in your .env file")
        return False
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = test_email_reader()
    exit(0 if success else 1)

