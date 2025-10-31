from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
import os.path
import base64


def send_email():
    sender = "emailsonpython@gmail.com"
    receiver = "emailsonpython@gmail.com"

    # Creates a MIMEMultipart object with the email parameters
    # MIMEMultipart: if an email will be sent with attachment
    # MIMEText: if an email will be sent as plain text
    message = MIMEMultipart()
    message['From'] = sender
    message['To'] = receiver
    message['Subject'] = "Test email"
    body_text = "Hi there. This message is sent from Python."

    # Attaches body to email
    message.attach(MIMEText(body_text, "plain"))

    # Opens ics file in binary mode
    filename = "event.ics"
    with open(filename, 'rb') as attachment:
        # Adds file as application/octet-stream
        # Email client can usually download this automatically as attachment
        part = MIMEBase("application", "octet-stream")
        part.set_payload(attachment.read())

    # Sets the Content-Disposition attribute with the file name
    part.add_header("Content-Disposition", f"attachment; filename= {filename}")

    # Adds attachment to message
    message.attach(part)

    # Encodes the message as a base64url string
    raw_message = base64.urlsafe_b64encode(message.as_bytes())
    raw_message = raw_message.decode()

    # Creates a dictionary with the raw message and the threadId
    body = {'raw': raw_message, 'threadId': None}

    # Note: If modifying these scopes, delete the file token.json.
    scopes = ['https://www.googleapis.com/auth/gmail.send']

    creds = None
    # The file token.json stores the user's access and refresh tokens, and is created
    # automatically when the authorization flow completes for the first time.
    if os.path.exists('../EventReminder/token.json'):
        creds = Credentials.from_authorized_user_file('../EventReminder/token.json', scopes)

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                '../EventReminder/credentials.json', scopes)
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        with open('../EventReminder/token.json', 'w') as token:
            token.write(creds.to_json())

    try:
        # Builds a service object for the Gmail API
        service = build('gmail', 'v1', credentials=creds)

        # Sends email via the Gmail API
        result = service.users().messages().send(userId=sender, body=body).execute()
        print(result)

    except HttpError as error:
        # Handle errors from gmail API
        print(f'An error occurred: {error}')


send_email()
