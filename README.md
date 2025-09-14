1. README.md
# Gmail Bulk Email Deletion

A Python script to automatically move emails from specific senders to Gmail Trash. Supports logging, CSV summary, and scheduled automation via cron on macOS.

## Features
- Move emails from multiple senders to Trash safely.
- Handles large inboxes with pagination.
- Optional CSV summary of emails deleted, with date-based filenames.
- Fully automated version for cron jobs (no interactive prompts).

## Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd GmailBulkEmailDeleteFromSender

2. **Install dependencies:**

pip install -r requirements.txt


3. **Enable Gmail API and download credentials:**

Go to Google Cloud Console

Enable Gmail API.

Create OAuth Client ID (Desktop App) and download credentials.json.

Place it in the project folder.

4. **Create emails.txt with one sender per line:**

english-digest-noreply@quora.com
newsletter@example.com
spam@example.org


5. **Run the script manually:**

python GmailBulkDelete.py


6. **Set up automated cron job (macOS):**

crontab -e


Add the line:

0 2 * * 0 /usr/local/bin/python3 /path/to/GmailBulkDelete.py >> /path/to/GmailDelete.log 2>&1

**Notes**

-->> Emails are moved to Trash, so they are recoverable for 30 days.

-->> Delete token.json if you change scopes or credentials.

