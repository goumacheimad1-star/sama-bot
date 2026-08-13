Import sqlite3
import telebot
from telebot import types

TOKEN = '8876365193:AAF_fxMH_xrgwrZEJD3lxdKAP-C_sHL8mA8'
bot = telebot.TeleBot(TOKEN)


# دالة حساب التكلفة والربح
def calculate_profit(amount_val):
  cost = amount_val * 0.96
  profit = amount_val - cost
  return amount_val, round(cost, 2), round(profit, 2)


@bot.message_handler(commands=['start'])
def send_welcome(message):
  bot.send_message(message.chat.id, 'أهلاً بك، أرسل رقم الهاتف للبدء.')


# 1. استقبال الرقم وحده (10 أرقام تبدأ بـ 0)
@bot.message_handler(
    func=lambda m: m.text
    and m.text.isdigit()
    and len(m.text) == 10
    and m.text.startswith('0')
)
def handle_pure_phone(message):
  phone = message.text
  bot.send_message(
      message.chat.id, f'Mobilis\nانتظر قليلاً سيتم التحقق عروض الشريحة: {phone}'
  )

  markup = types.InlineKeyboardMarkup(row_width=4)
  markup.add(types.InlineKeyboardButton('Offres SAMA Mix', callback_data='none'))
  markup.add(
      types.InlineKeyboardButton('Mix 50', callback_data=f'mix_{phone}_50'),
      types.InlineKeyboardButton('Mix 100', callback_data=f'mix_{phone}_100'),
      types.InlineKeyboardButton('Mix 500', callback_data=f'mix_{phone}_500'),
      types.InlineKeyboardButton(
          'Mix 1000', callback_data=f'mix_{phone}_1000'
      ),
  )
  markup.add(
      types.InlineKeyboardButton(
          'Mix 1500', callback_data=f'mix_{phone}_1500'
      ),
      types.InlineKeyboardButton(
          'Mix 2000', callback_data=f'mix_{phone}_2000'
      ),
  )

  markup.add(types.InlineKeyboardButton('Offres SAMA Talk', callback_data='none'))
  markup.add(
      types.InlineKeyboardButton('Talk 500', callback_data=f'talk_{phone}_500'),
      types.InlineKeyboardButton(
          'Talk 1000', callback_data=f'talk_{phone}_1000'
      ),
      types.InlineKeyboardButton(
          'Talk 1500', callback_data=f'talk_{phone}_1500'
      ),
      types.InlineKeyboardButton(
          'Talk 2000', callback_data=f'talk_{phone}_2000'
      ),
  )

  markup.add(types.InlineKeyboardButton('Offres SAMA Net', callback_data='none'))
  markup.add(
      types.InlineKeyboardButton('Net 500', callback_data=f'net_{phone}_500'),
      types.InlineKeyboardButton('Net 1000', callback_data=f'net_{phone}_1000'),
      types.InlineKeyboardButton('Net 1500', callback_data=f'net_{phone}_1500'),
      types.InlineKeyboardButton('Net 2000', callback_data=f'net_{phone}_2000'),
  )

  markup.add(types.InlineKeyboardButton('إلغاء ❌', callback_data='cancel'))
  markup.add(types.InlineKeyboardButton('🎁 بطاقات', callback_data='cards'))
  markup.add(
      types.InlineKeyboardButton('رصيد : 2559.28 دج', callback_data='balance'),
      types.InlineKeyboardButton('الارباح : 3950.6 دج', callback_data='profit'),
  )
  markup.add(
      types.InlineKeyboardButton('💰 تحويل الارباح', callback_data='withdraw'),
      types.InlineKeyboardButton('👨‍💼 حسابك', callback_data='account'),
      types.InlineKeyboardButton('📅 سجل التحويلات', callback_data='history'),
  )
  markup.add(
      types.InlineKeyboardButton('📗 دليل الاستخدام', callback_data='guide'),
      types.InlineKeyboardButton('👍 اتصل بنا', callback_data='contact'),
  )

  bot.send_message(message.chat.id, 'Mobilis', reply_markup=markup)


# 2. معالجة النجمة (*) وإظهار Oui و Non
@bot.message_handler(func=lambda m: m.text and '*' in m.text)
def handle_star(message):
  try:
    phone, amount_str = message.text.split('*')
    amount, cost, profit = calculate_profit(float(amount_str))
    text = f'ملخص العملية: 💰\nالرقم: {phone} 📱\nالمبلغ: {amount} دج 💵\nالتكلفة: {cost} دج 🧾\nربحك المتوقع: {profit} دج 📈\n\nهل تؤكد الشحن؟'

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton('Oui', callback_data=f'yes_{phone}_{amount}'),
        types.InlineKeyboardButton(
            'Non', callback_data=f'no_{phone}_{amount}'
        ),
    )
    bot.send_message(message.chat.id, text, reply_markup=markup)
  except:
    bot.send_message(
        message.chat.id, 'خطأ في التنسيق، استخدم مثلاً: 0664157346*100'
    )


# 3. معالجة الحرف (p) وإظهار Oui و Non
@bot.message_handler(func=lambda m: m.text and 'p' in m.text.lower())
def handle_p(message):
  try:
    text_lower = message.text.lower()
    phone, amount_str = text_lower.split('p')
    amount, cost, profit = calculate_profit(float(amount_str))
    text = f'ملخص العملية: 💰\nالرقم: {phone} 📱\nالمبلغ: {amount} دج 💵\nالتكلفة: {cost} دج 🧾\nربحك المتوقع: {profit} دج 📈\n\nهل تؤكد الشحن؟'

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton('Oui', callback_data=f'yes_{phone}_{amount}'),
        types.InlineKeyboardButton(
            'Non', callback_data=f'no_{phone}_{amount}'
        ),
    )
    bot.send_message(message.chat.id, text, reply_markup=markup)
  except:
    bot.send_message(
        message.chat.id, 'خطأ في التنسيق، استخدم مثلاً: 0664157346p100'
    )


bot.infinity_polling()
الان لاضافةoui   non  اقوم بنسخ هدا الكود الجديد
