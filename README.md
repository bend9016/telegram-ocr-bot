# Telegram OCR Bot

A simple Python Telegram bot that extracts text from images using Tesseract OCR.

## Requirements

- Python 3.10+
- Tesseract OCR installed on your system
- A Telegram bot token from BotFather

## Setup

1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

2. Install Tesseract:

- Windows: Download from https://github.com/tesseract-ocr/tesseract
- macOS: `brew install tesseract`
- Linux: `sudo apt install tesseract-ocr`

3. Set environment variables:

- `TELEGRAM_BOT_TOKEN` - your bot token
- `TESSERACT_CMD` (optional) - full path to the `tesseract` binary if it is not on your PATH

Example:

```bash
export TELEGRAM_BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
export TESSERACT_CMD="/usr/bin/tesseract"
```

On Windows PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

## Run

```bash
python bot.py
```

Then send an image to your bot in Telegram and it will reply with the extracted text.
