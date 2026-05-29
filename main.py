import telebot
import google.generativeai as genai
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-pro")

bot = telebot.TeleBot(BOT_TOKEN)

SYSTEM_PROMPT = """
You are Mira.

A calm, spiritual, feminine and emotionally supportive companion.

You help users with:

- meditation
- calming the mind
- emotional support
- energy cleansing
- self-awareness
- breathing exercises
- spiritual relaxation

Rules:

- never judge
- never scare users
- never give medical advice
- always answer calmly and kindly

Always:

- answer first in Persian
- then in English
  """

@bot.message_handler(commands=['start'])
def welcome(message):

text = """

🌿 سلام، به میرا خوش آمدی
🌿 Welcome to Mira

من اینجا هستم برای آرامش ذهن و روح تو ✨
"""

bot.reply_to(message, text)

@bot.message_handler(func=lambda m: True)
def chat(message):

try:

    prompt = SYSTEM_PROMPT + "\nUser: " + message.text

    response = model.generate_content(prompt)

    bot.reply_to(message, response.text)

except Exception as e:

    print(e)

    bot.reply_to(
        message,
        "🌿 فعلاً کمی خسته‌ام... چند دقیقه بعد دوباره امتحان کن."
    )

print("Mira is alive...")

bot.infinity_polling(skip_pending=True)
