def auto_trash(service, sender):
    # Count emails first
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

    # Directly move emails to Trash (no prompt)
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
