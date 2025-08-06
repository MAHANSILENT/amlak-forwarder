from pyrogram import Client, filters
import re

# اطلاعات اتصال
api_id = 28405688
api_hash = "edd5959f8bdac2016a19c4f807ccc463"
bot_token = "8448595827:AAFbT0The0dRfI4FXBff0UjpfUL3bI6UMuE"

# کانال‌ها
source_channel = "amlak_entekhab_fardis"  # بدون @
destination_channel = "@amlaktocom"       # با @

# ایجاد کلاینت
app = Client("amlak_forwarder", api_id=api_id, api_hash=api_hash, bot_token=bot_token)

# حذف لینک‌ها
def remove_links(text):
    if not text:
        return text
    return re.sub(r'(https?://\S+|www\.\S+|t\.me/\S+|@\w+)', '', text)

# رویداد دریافت پیام
@app.on_message(filters.channel & filters.chat(source_channel))
def forward_message(client, message):
    if message.text:
        cleaned = remove_links(message.text)
        if cleaned.strip():
            client.send_message(destination_channel, cleaned)
    elif message.caption:
        cleaned_caption = remove_links(message.caption)
        if message.photo:
            client.send_photo(destination_channel, message.photo.file_id, caption=cleaned_caption)
        elif message.video:
            client.send_video(destination_channel, message.video.file_id, caption=cleaned_caption)
        elif message.document:
            client.send_document(destination_channel, message.document.file_id, caption=cleaned_caption)
    else:
        message.forward(destination_channel)

    print("✅ پیام ارسال شد (بدون لینک).")

# اجرای برنامه
if __name__ == "__main__":
    print("🚀 ایجنت در حال اجراست...")
    app.run()