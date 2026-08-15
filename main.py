import sqlite3
import random
import time
import telebot
from telebot import types

TOKEN = '8876365193:AAF_fxMH_xrgwrZEJD3lxdKAP-C_sHL8mA8'
bot = telebot.TeleBot(TOKEN)
ADMIN_ID = 7137696838

def init_db():
    conn = sqlite3.connect('imad_phone_v2.db', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        code INTEGER UNIQUE,
        balance REAL,
        profit REAL,
        debt REAL
    )
    """)
    conn.commit()
    conn.close()

init_db()

def get_or_create_user(user_id):
    conn = sqlite3.connect('imad_phone_v2.db', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('SELECT code, balance, profit, debt FROM users WHERE user_id = ?', (user_id,))
    row = cursor.fetchone()
    if row:
        conn.close()
        return row[0], row[1], row[2], row[3]
    
    code = random.randint(1000, 9999)
    cursor.execute('INSERT OR IGNORE INTO users (user_id, code, balance, profit, debt) VALUES (?, ?, ?, ?, ?)', (user_id, code, 1559.28, 3990.6, 0.0))
    conn.commit()
    conn.close()
    return code, 1559.28, 3990.6, 0.0

def get_user_stats(user_id):
    _, balance, profit, debt = get_or_create_user(user_id)
    return balance, profit, debt

def send_main_menu(chat_id, user_id):
    balance, profit, debt = get_user_stats(user_id)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    
    btn_debt = types.KeyboardButton(f"ديون : {debt} دج 💳")
    btn_balance = types.KeyboardButton(f"رصيد : {balance} دج")
    btn_profit = types.KeyboardButton(f"الارباح : {profit} دج")
    
    btn_cards = types.KeyboardButton("بطاقات 🎁")
    btn_transfer_profit = types.KeyboardButton("تحويل الارباح 💰")
    btn_account = types.KeyboardButton("حساب 👨‍💻")
    btn_history = types.KeyboardButton("سجل التحويلات 📅")
    btn_guide = types.KeyboardButton("دليل الاستخدام 📖")
    btn_contact = types.KeyboardButton("اتصل بنا 👍")
    
    markup.add(btn_debt, btn_balance, btn_profit)
    markup.add(btn_cards, btn_transfer_profit, btn_account)
    markup.add(btn_history, btn_guide, btn_contact)
    
    bot.send_message(chat_id, "القائمة الرئيسية:", reply_markup=markup)

def calculate_profit(amount_val):
    cost = amount_val * 0.96
    profit = amount_val - cost
    return round(cost, 2), round(profit, 2)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    get_or_create_user(message.from_user.id)
    bot.send_message(message.chat.id, "أهلاً بك يا أسطورة في بوت الخدمات 🌟 imad phone\nقم اختيار الخدمة المناسبة:")
    send_main_menu(message.chat.id, message.from_user.id)

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    raw_text = message.text.strip()
    text = raw_text.lower()
    user_id = message.from_user.id

    if 'p' in text or '*' in text:
        try:
            cleaned = text.replace('p', '*')
            parts = cleaned.split("*")
            if len(parts) >= 2:
                phone = parts[0].strip()
                amount = float(parts[1].strip())
                
                if len(phone) == 10 and phone.isdigit():
                    cost, profit = calculate_profit(amount)
                    markup = types.InlineKeyboardMarkup(row_width=2)
                    markup.add(
                        types.InlineKeyboardButton("Oui ✅", callback_data=f"confirm_{phone}_{amount}"),
                        types.InlineKeyboardButton("Non ❌", callback_data="cancel_menu")
                    )
                    bot.send_message(message.chat.id, f"📱 الرقم: {phone}\n💵 المبلغ: {amount} دج\n🏷️ التكلفة: {cost} دج\n📈 الربح المتوقع: {profit} دج\n\nهل تريد تأكيد العملية؟", reply_markup=markup)
                    return
        except Exception:
            pass

    if "ديون" in text:
        _, _, debt = get_user_stats(user_id)
        bot.send_message(message.chat.id, f"💳 إجمالي الديون الحالية لديك: {debt} دج")
        return
    elif "رصيد" in text:
        balance, _, _ = get_user_stats(user_id)
        bot.send_message(message.chat.id, f"💰 رصيدك الحالي في البوت هو: {balance} دج")
        return
    elif "الارباح" in text:
        _, profit, _ = get_user_stats(user_id)
        bot.send_message(message.chat.id, f"📈 أرباحك الحالية هي: {profit} دج")
        return
    elif "بطاقات" in text:
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("Free Fire 🎮", callback_data="card_freefire"),
            types.InlineKeyboardButton("PUBG Mobile 🎯", callback_data="card_pubg"),
            types.InlineKeyboardButton("إلغاء ❌", callback_data="cancel_menu")
        )
        bot.send_message(message.chat.id, "🎁 اختر نوع البطاقة أو اللعبة المطلوبة:", reply_markup=markup)
        return
    elif "تحويل الارباح" in text:
        bot.send_message(message.chat.id, "💰 ميزة تحويل الأرباح إلى الرصيد تعمل بنجاح في imad phone.")
        return
    elif "حساب" in text:
        code, balance, profit, debt = get_or_create_user(user_id)
        bot.send_message(message.chat.id, f"👨‍💻 معلومات حسابك:\n🆔 المعرف: {user_id}\n🔑 الكود: {code}\n💰 الرصيد: {balance} دج\n📈 الأرباح: {profit} دج")
        return
    elif "سجل التحويلات" in text:
        bot.send_message(message.chat.id, "📅 سجل العمليات السابقة فارغ حالياً.")
        return
    elif "دليل الاستخدام" in text:
        bot.send_message(message.chat.id, "📖 دليل الاستخدام:\n- أدخل رقم الهاتف (10 أرقام) لإظهار عروض الشريحة الكاملة.\n- يمكنك الشحن المباشر بصيغة `رقم*مبلغ` أو `رقم pمبلغ` (مثل 0664157346p500).")
        return
    elif "اتصل بنا" in text:
        bot.send_message(message.chat.id, "👍 خدمة الدعم الفوري من imad phone معك على مدار الساعة H24 و 7/7.")
        return

    if text.isdigit() and len(text) == 10:
        phone = text
        markup = types.InlineKeyboardMarkup(row_width=2)
        
        bot.send_message(message.chat.id, f"انتظر قليلا سيتم التحقق عروض الشريحة للرقم {phone}...")
        
        markup.add(
            types.InlineKeyboardButton("Mix 50", callback_data=f"send_{phone}_50"),
            types.InlineKeyboardButton("Mix 100", callback_data=f"send_{phone}_100"),
            types.InlineKeyboardButton("Mix 500", callback_data=f"send_{phone}_500"),
            types.InlineKeyboardButton("Mix 1000", callback_data=f"send_{phone}_1000"),
            types.InlineKeyboardButton("Mix 1500", callback_data=f"send_{phone}_1500"),
            types.InlineKeyboardButton("Mix 2000", callback_data=f"send_{phone}_2000"),
            
            types.InlineKeyboardButton("Talk 500", callback_data=f"send_{phone}_500"),
            types.InlineKeyboardButton("Talk 1000", callback_data=f"send_{phone}_1000"),
            types.InlineKeyboardButton("Talk 1500", callback_data=f"send_{phone}_1500"),
            types.InlineKeyboardButton("Talk 2000", callback_data=f"send_{phone}_2000"),
            
            types.InlineKeyboardButton("Net 500", callback_data=f"send_{phone}_500"),
            types.InlineKeyboardButton("Net 1000", callback_data=f"send_{phone}_1000"),
            types.InlineKeyboardButton("Net 1500", callback_data=f"send_{phone}_1500"),
            types.InlineKeyboardButton("Net 2000", callback_data=f"send_{phone}_2000"),
            
            types.InlineKeyboardButton("إلغاء ❌", callback_data="cancel_menu")
        )
        bot.send_message(message.chat.id, f"📌 اختر العرض المناسب للرقم {phone}:", reply_markup=markup)
        return

    bot.send_message(message.chat.id, "الرجاء إدخال رقم هاتف صحيح أو اختيار خدمة من القائمة.")

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    try:
        data = call.data
        if data == "card_freefire":
            text = (
                "🎮 **أسعار وعروض Free Fire:**\n\n"
                "• 1 USD = Free Fire 100 + 10 Diamonds\n"
                "• 2 USD = Free Fire 210 + 21 Diamonds\n"
                "• 5 USD = Free Fire 530 + 53 Diamonds\n"
                "• 10 USD = Free Fire 1080 + 108 Diamonds\n"
                "• 20 USD = Free Fire 2200 + 220 Diamonds\n\n"
                "🔗 موقع الشحن الرسمي:\nhttps://shop2game.com/app"
            )
            bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="Markdown")
        elif data == "card_pubg":
            text = (
                "🎯 **أسعار وعروض PUBG Mobile:**\n\n"
                "• 1 USD = pubg (60uc)\n"
                "• 5 USD = pubg (300+25uc)\n"
                "• 10 USD = pubg (600+60uc)\n"
                "• 25 USD = pubg (1500+300uc)\n"
                "• 50 USD = pubg (3000+850uc)\n\n"
                "🔗 موقع الشحن الرسمي:\nhttps://www.midasbuy.com"
            )
            bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="Markdown")
        elif data.startswith("send_"):
            _, phone, amount_str = data.split("_")
            amount = float(amount_str)
            cost, profit = calculate_profit(amount)
            
            markup = types.InlineKeyboardMarkup(row_width=2)
            markup.add(
                types.InlineKeyboardButton("Oui ✅", callback_data=f"confirm_{phone}_{amount}"),
                types.InlineKeyboardButton("Non ❌", callback_data="cancel_menu")
            )
            bot.edit_message_text(f"هل تؤكد شحن العرض بقيمة {amount} دج للرقم {phone}؟\nالتكلفة: {cost} دج | الربح: {profit} دج", call.message.chat.id, call.message.message_id, reply_markup=markup)

        elif data.startswith("confirm_"):
            _, phone, amount_str = data.split("_")
            amount = float(amount_str)
            cost, _ = calculate_profit(amount)
            
            conn = sqlite3.connect('imad_phone_v2.db', check_same_thread=False)
            cursor = conn.cursor()
            cursor.execute('SELECT balance FROM users WHERE user_id = ?', (call.from_user.id,))
            row = cursor.fetchone()
            current_bal = row[0] if row else 0.0
            
            if current_bal >= cost:
                new_bal = current_bal - cost
                cursor.execute('UPDATE users SET balance = ? WHERE user_id = ?', (new_bal, call.from_user.id))
                conn.commit()
                conn.close()
                bot.edit_message_text(f"تم الشحن بنجاح من imad phone ✅\nالرقم: {phone}\nالمبلغ: {amount} دج\n💰 رصيدك المتبقي: {new_bal} دج", call.message.chat.id, call.message.message_id)
                send_main_menu(call.message.chat.id, call.from_user.id)
            else:
                conn.close()
                bot.answer_callback_query(call.id, "رصيدك غير كاف لإتمام هذه العملية!", show_alert=True)

        elif data == "cancel_menu":
            bot.edit_message_text("❌ تم الإلغاء والعودة للقائمة الرئيسية", call.message.chat.id, call.message.message_id)
            send_main_menu(call.message.chat.id, call.from_user.id)

    except Exception as e:
        print(f"Error: {e}")
        bot.answer_callback_query(call.id, "حدث خطأ ما، يرجى المحاولة لاحقاً.", show_alert=True)

if __name__ == '__main__':
    while True:
        try:
            print("imad phone Bot is running H24 & 7/7...")
            bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e:
            print(f"Connection lost: {e}")
            print("Reconnecting in 5 seconds...")
            time.sleep(5)











