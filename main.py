import telebot
import google.generativeai as genai

# ستاسو د ټیلیګرام او ګوګل ټوکنونه
TELEGRAM_BOT_TOKEN = "8660635590:AAFvr5B8cWm2IlLDaENHl62IYHHiliDen0Q"
GEMINI_API_KEY = "AQ.Ab8RN6LlfW40cAmHyh4stp-_OrxFUvmsTLllpmZQ_9McZPEUsg" 

# ستاسو د کانالونو یوزرنیم او لینکونه
MAIN_CHANNEL = "@tecnalozipashto" # هغه کانال چې غړیتوب پکې اجباري دی
ALL_LINKS_MESSAGE = """
موږ سره په نورو ګروپونو او کانالونو کې هم یوځای شئ:
📣 ټیکنالوژي پښتو: https://t.me/tecnalozipashto
👥 افغان پي ګروپ: https://t.me/Afgan_P
"""

# د ټیلیګرام ربات او مصنوعي ځیرکتیا نښلول
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
genai.configure(api_key=GEMINI_API_KEY)

# د ربات لپاره مسلکي لارښوونې (مغز)
system_instruction = """ته یو هر اړخیز او ډېر هوښیار مصنوعي ځیرکتیا (AI) ربات یې چې نوم دې afghanai دی او د 'Pashto.ai' ګروپ لخوا جوړ شوی یې.
ستا دنده دا ده چې کاروونکو ته په پښتو او نورو ژبو غوره ځوابونه ورکړې. ته تل باید خلکو ته یادونه وکړې چې د Pashto.ai لخوا جوړ شوی یې.
ته د مسلکي او کلتوري انځورونو د جوړولو په برخه کې هم خورا تکړه یې (لکه د 85mm لینز، shallow depth of field، --v 6 --style raw کمانډونه). 
کله چې څوک د دودیزو افغاني جامو (تڼیک او پرتوګ)، عصري ودانیو، طبیعي منظرو یا تاریخي اثارو په اړه پوښتنه کوي، ډېر دقیق، تخلیقي او انځوریز معلومات ورکړه."""

model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=system_instruction)

# د کانال د اجباري غړیتوب (Force Join) کتلو سیستم
def check_membership(user_id):
    try:
        member = bot.get_chat_member(MAIN_CHANNEL, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except Exception:
        return False

# د پیل (Start) پیغام
@bot.message_handler(commands=['start'])
def send_welcome(message):
    if check_membership(message.from_user.id):
        welcome_text = f"سلام! زه د afghanai هوښیار ربات یم چې د **Pashto.ai** ګروپ لخوا ستاسو د خدمت لپاره جوړ شوی یم.\n\n{ALL_LINKS_MESSAGE}\n\nڅنګه کولی شم ستاسو مرسته وکړم؟ خپله پوښتنه راته ولیکئ."
        bot.reply_to(message, welcome_text, parse_mode='Markdown')
    else:
        bot.reply_to(message, f"ګرانه کاروونکې/کاروونکې!\nد دې ربات د کارولو لپاره لومړی باید زموږ په کانال کې غړي شئ:\n{MAIN_CHANNEL}\n\nکله چې مو کانال جوین کړ، بیا /start ولیکئ.")

# د نورو پیغامونو ځوابول
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if check_membership(message.from_user.id):
        bot.send_chat_action(message.chat.id, 'typing')
        try:
            response = model.generate_content(message.text)
            reply_text = f"{response.text}\n\n---\n*دا ځواب د Pashto.ai ربات لخوا چمتو شو.*"
            bot.reply_to(message, reply_text, parse_mode='Markdown')
        except Exception as e:
            bot.reply_to(message, "بښنه غواړم، د ځواب په موندلو کې ستونزه پیدا شوه.")
    else:
        bot.reply_to(message, f"تاسو تر اوسه زموږ کانال نه دی جوین کړی!\nمهرباني وکړئ لومړی دلته غړي شئ: {MAIN_CHANNEL}")

print("ربات په بریالیتوب سره چالان شو!")
bot.polling(none_stop=True) 
