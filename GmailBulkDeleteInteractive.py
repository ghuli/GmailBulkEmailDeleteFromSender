import os.path
import csv
from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def get_credentials():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds

def preview_and_trash(service, sender):
    # Preview number of emails
    total_messages = 0
    page_token = None
    while True:
        results = service.users().messages().list(
            userId='me',
            q=f'from:{sender}',
            pageToken=page_token,
            maxResults=500
        ).execute()
        messages = results.get('messages', [])
        total_messages += len(messages)
        page_token = results.get('nextPageToken')
        if not page_token:
            break

    if total_messages == 0:
        print(f"No emails found from {sender}.")
        return 0

    print(f"\nFound {total_messages} emails from {sender}.")
    confirm = input(f"Do you want to move these emails to Trash? (yes/no): ").strip().lower()
    if confirm != 'yes':
        print(f"Skipping emails from {sender}.")
        return 0

    # Move emails to Trash
    trashed_count = 0
    page_token = None
    while True:
        results = service.users().messages().list(
            userId='me',
            q=f'from:{sender}',
            pageToken=page_token,
            maxResults=500
        ).execute()
        messages = results.get('messages', [])
        if not messages:
            break

        for msg in messages:
            service.users().messages().trash(userId='me', id=msg['id']).execute()
            trashed_count += 1

        page_token = results.get('nextPageToken')
        if not page_token:
            break

    print(f"Moved {trashed_count} emails from {sender} to Trash.")
    return trashed_count

def main():
    creds = get_credentials()
    service = build('gmail', 'v1', credentials=creds)

    # Read email IDs from file
    try:
        with open('emails.txt', 'r') as f:
            email_list = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("emails.txt file not found. Please create the file with one email per line.")
        return

    if not email_list:
        print("No email IDs found in emails.txt.")
        return

    summary = {}
    for sender in email_list:
        deleted_count = preview_and_trash(service, sender)
        summary[sender] = deleted_count

    # Print summary
    print("\nSummary of emails moved to Trash:")
    print("---------------------------------")
    for sender, count in summary.items():
        print(f"{sender}: {count} emails")
    print("---------------------------------")
    print(f"Total emails moved to Trash: {sum(summary.values())}")

    # Save summary to CSV with date in filename
    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    csv_filename = f"email_trash_summary_{date_str}.csv"

    with open(csv_filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Sender", "Emails Moved to Trash"])
        for sender, count in summary.items():
            writer.writerow([sender, count])
        writer.writerow([])
        writer.writerow(["Total", sum(summary.values())])

    print(f"\nSummary saved to {csv_filename}")

if __name__ == '__main__':
    main()
