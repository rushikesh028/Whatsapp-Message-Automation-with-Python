# WhatsApp Message Automation with Python

A simple Python command-line application that sends WhatsApp messages through the **Twilio WhatsApp Sandbox** and lets you schedule a message for a specific date and time.

## Features

- Send WhatsApp messages using the Twilio REST API.
- Schedule a message for a future date and time.
- Personalize a message by replacing `{name}` with the name entered by the user.
- Load Twilio credentials from environment variables instead of hardcoding them in the source code.
- Validate the date and time input format before scheduling.

## Tech Stack

- **Python**
- **Twilio Python Helper Library**
- **python-dotenv**

## Project Structure

```text
Whatsapp-Message-Automation-with-Python/
├── main.py
├── .env              # Local credentials; do not commit this file
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.9 or later
- A Twilio account
- Access to the Twilio WhatsApp Sandbox
- A WhatsApp number that has joined your Twilio Sandbox

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rushikesh028/Whatsapp-Message-Automation-with-Python.git
cd Whatsapp-Message-Automation-with-Python
```

### 2. Create a virtual environment (recommended)

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install twilio python-dotenv
```

### 4. Configure Twilio credentials

Create a file named `.env` in the project's root directory:

```env
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
```

Replace the placeholder values with your credentials from the [Twilio Console](https://console.twilio.com/).

**Never commit the `.env` file or expose your Twilio Auth Token.** If a credential has been exposed, rotate it in the Twilio Console.

Ensure your `.gitignore` includes:

```gitignore
.env
.venv/
venv/
__pycache__/
*.py[cod]
```

### 5. Configure the WhatsApp Sandbox

1. Sign in to the [Twilio Console](https://console.twilio.com/).
2. Open the WhatsApp Sandbox configuration under Messaging.
3. Follow Twilio's instructions to connect your WhatsApp number to the Sandbox.
4. Make sure the destination number has joined the Sandbox before testing.
5. The current script uses `whatsapp:+14155238886` as the sender. Confirm that this matches the sender shown in your Twilio Sandbox configuration.

Sandbox messaging is intended for testing and is subject to Twilio's current Sandbox rules and restrictions.

## Run the Application

Run the following command from the project directory:

```bash
python main.py
```

The program prompts you to enter:

1. Your name
2. The recipient's WhatsApp number, including country code
3. The message body
4. The scheduled date (`YYYY-MM-DD`)
5. The scheduled time (`HH:MM`, 24-hour format)

Use `{name}` in the message body to insert the name entered in the first prompt.

**Example message:**

```text
Hello {name}, this is your scheduled WhatsApp message.
```

If the chosen date and time are in the future, the script waits until that time and then attempts to send the message. If the selected time has already passed, the script sends the message immediately.

## Scheduling: Important Notes

- Scheduling uses Python's `time.sleep()` function. The Python process and computer must remain running until the scheduled time.
- Closing the terminal, stopping the script, or shutting down the computer will prevent the scheduled message from being sent.
- This implementation handles one message per run. It does not provide persistent scheduling, a background worker, a database, or a message queue.
- The schedule is based on the computer's local date and time. Check that the system clock and time zone are correct.
- Sending and delivery are subject to Twilio availability, WhatsApp policies, Sandbox restrictions, and recipient eligibility.

## Troubleshooting

### Missing credentials

Check that `.env` is in the project root and contains the exact variable names `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`. Also confirm that `python-dotenv` is installed and `load_dotenv()` is called in the application.

### Twilio authentication error

Verify the Account SID and current Auth Token in the Twilio Console. Replace any token that has been exposed or revoked.

### Message is not sent or delivered

Confirm that the recipient has joined your Twilio WhatsApp Sandbox and that the sender configured in `main.py` matches the Sandbox sender. Check the message status and error details in the Twilio Console.

### Invalid date or time

Use `YYYY-MM-DD` for the date and 24-hour `HH:MM` for the time. For example: `2026-12-15` and `18:30`.

## Possible Future Enhancements

- Support multiple scheduled messages.
- Store scheduled messages and delivery statuses in a database.
- Use a persistent scheduler or task queue so schedules survive application restarts.
- Add a web interface to create and manage scheduled messages.
- Add logging, automated tests, and improved error handling.

## Author

**Rushikesh Asawale**  
GitHub: [@rushikesh028](https://github.com/rushikesh028)

## License

No license has been specified for this repository. Unless a license is added, the repository's contents remain subject to the owner's rights.
