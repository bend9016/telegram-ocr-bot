import logging
import os
from io import BytesIO

from PIL import Image
import pytesseract
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

TESSERACT_CMD = os.environ.get("TESSERACT_CMD", "tesseract")
pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hello! 👋 I am your OCR bot developed by Kon Khmer.\n\n"
        "Send me a photo or an image file, and I will extract the text from it for you.\n\n"
        "How to use:\n"
        "1. Send a clear photo of text or an image file.\n"
        "2. Wait a moment while I read the text.\n"
        "3. I will reply with the extracted text.\n\n"
        "Supported input: photos, screenshots, and image documents."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Usage guide:\n"
        "- Send a photo or image file containing text.\n"
        "- I will return the recognized text from the image.\n"
        "- If the text is not detected, try a clearer or higher-resolution image.\n\n"
        "Commands:\n"
        "/start - show welcome message and usage guide\n"
        "/help - show this help message"
    )


async def extract_text_from_image(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message
    if message is None:
        return

    photo = None
    if message.photo:
        photo = message.photo[-1]
    elif message.document and message.document.mime_type.startswith("image/"):
        photo = message.document

    if not photo:
        await message.reply_text("Please send an image or a photo to extract text.")
        return

    try:
        file = await photo.get_file()
        image_bytes = BytesIO()
        await file.download_to_memory(out=image_bytes)
        image_bytes.seek(0)

        with Image.open(image_bytes) as image:
            image = image.convert("RGB")
            text = pytesseract.image_to_string(image, lang="eng")

        text = text.strip()
        if not text:
            await message.reply_text("No text was detected in the image.")
            return

        await message.reply_text(text)
    except pytesseract.TesseractError as exc:
        logger.exception("Tesseract OCR failed")
        error_text = str(exc)
        if "Can't load language" in error_text or "Invalid language" in error_text:
            await message.reply_text(
                "OCR language data is missing. Please install Khmer language data (khm.traineddata) "
                "for Tesseract or set OCR_LANG to a supported language."
            )
        else:
            await message.reply_text(
                "Sorry, I could not process the image. Please try again with a different image."
            )
    except Exception as exc:
        logger.exception("Failed to process image")
        await message.reply_text(
            "Sorry, I could not process the image. Please try again with a different image."
        )


def main() -> None:
    if not BOT_TOKEN:
        raise ValueError(
            "TELEGRAM_BOT_TOKEN environment variable is not set."
        )

    application = ApplicationBuilder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(
        MessageHandler(filters.PHOTO | filters.Document.IMAGE, extract_text_from_image)
    )

    logger.info("Starting Telegram OCR bot...")
    application.run_polling()


if __name__ == "__main__":
    main()
