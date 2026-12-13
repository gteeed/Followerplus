import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import add_user, get_balance, add_channel, get_random_channel, check_channel_exists, update_user_language, get_user_language

# Дар ин ҷо ТОКЕНИ НАВИ худро гузоред!
BOT_TOKEN = "9069512970:AAH_4C0l0wyjKIr1GATrtVFErhoXq-iYilk"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

class BotStates(StatesGroup):
    waiting_for_language = State()
    waiting_for_channel = State()

# Луғат барои 10 забон
TEXTS = {
    'tj': {"start": "Лутфан, забони худро интихоб кунед:", "menu": "Салом, {}!\nБа платформаи афзоиши аудитория хуш омадед.\nБаланси шумо: {} балл\nТугмаеро интихоб кунед:", "add_ch": "➕ Илова кардани канал", "get_task": "📋 Гирифтани вазифа", "wallet": "👛 Ҳамён", "adv": "📢 Реклама", "subs": "👥 Харидани обуначӣ"},
    'uz': {"start": "Iltimos, tilingizni tanlang:", "menu": "Salom, {}!\nAuditoriyani rivojlantirish platformasiga xush kelibsiz.\nBalansingiz: {} ball\nTugmani tanlang:", "add_ch": "➕ Kanal qo'shish", "get_task": "📋 Vazifa olish", "wallet": "👛 Hamyon", "adv": "📢 Reklama", "subs": "👥 Obunachi sotib olish"},
    'ru': {"start": "Пожалуйста, выберите язык:", "menu": "Привет, {}!\nДобро пожаловать на платформу роста аудитории.\nВаш баланс: {} баллов\nВыберите кнопку:", "add_ch": "➕ Добавить канал", "get_task": "📋 Получить задание", "wallet": "👛 Кошелек", "adv": "📢 Реклама", "subs": "👥 Купить подписчиков"},
    'en': {"start": "Please select your language:", "menu": "Hello, {}!\nWelcome to the audience growth platform.\nYour balance: {} points\nSelect a button:", "add_ch": "➕ Add Channel", "get_task": "📋 Get Task", "wallet": "👛 Wallet", "adv": "📢 Advertising", "subs": "👥 Buy Subscribers"},
    'fa': {"start": "لطفا زبان خود را انتخاب کنید:", "menu": "سلام، {}!\nبه پلتفرم رشد مخاطبان خوش آمدید.\nموجودی شما: {} امتیاز\nیک دکمه را انتخاب کنید:", "add_ch": "➕ افزودن کانال", "get_task": "📋 دریافت وظیفه", "wallet": "👛 کیف پول", "adv": "📢 تبلیغات", "subs": "👥 خرید دنبال کننده"},
    'ar': {"start": "يرجى اختيار اللغة:", "menu": "مرحبا، {}!\nمرحبا بك في منصة نمو الجمهور.\nرصيدك: {} نقطة\nاختر زرًا:", "add_ch": "➕ إضافة قناة", "get_task": "📋 الحصول على مهمة", "wallet": "👛 محفظة", "adv": "📢 إعلان", "subs": "👥 شراء مشتركين"},
    'de': {"start": "Bitte wählen Sie Ihre Sprache:", "menu": "Hallo, {}!\nWillkommen auf der Plattform für Publikumswachstum.\nIhr Guthaben: {} Punkte\nWählen Sie eine Schaltfläche:", "add_ch": "➕ Kanal hinzufügen", "get_task": "📋 Aufgabe erhalten", "wallet": "👛 Geldbörse", "adv": "📢 Werbung", "subs": "👥 Abonnenten kaufen"},
    'it': {"start": "Seleziona la tua lingua:", "menu": "Ciao, {}!\nBenvenuto nella piattaforma di crescita del pubblico.\nIl tuo saldo: {} punti\nSeleziona un pulsante:", "add_ch": "➕ Aggiungi canale", "get_task": "📋 Ottieni attività", "wallet": "👛 Portafoglio", "adv": "📢 Pubblicità", "subs": "👥 Acquista abbonati"},
    'hi': {"start": "कृपया अपनी भाषा चुनें:", "menu": "नमस्ते, {}!\nदर्शक वृद्धि प्लेटफॉर्म पर आपका स्वागत है।\nआपका बैलेंस: {} अंक\nएक बटन चुनें:", "add_ch": "➕ चैनल जोड़ें", "get_task": "📋 कार्य प्राप्त करें", "wallet": "👛 बटुआ", "adv": "📢 विज्ञापन", "subs": "👥 ग्राहक खरीदें"},
    'zh': {"start": "请选择您的语言：", "menu": "你好, {}!\n欢迎来到受众增长平台。\n您的余额: {} 积分\n选择一个按钮：", "add_ch": "➕ 添加频道", "get_task": "📋 获取任务", "wallet": "👛 钱包", "adv": "📢 广告", "subs": "👥 购买订阅者"}
}

@dp.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    builder = InlineKeyboardBuilder()
    builder.button(text="🇹🇯 Тоҷикӣ", callback_data="lang_tj")
    builder.button(text="🇺🇿 Ӯзбекӣ", callback_data="lang_uz")
    builder.button(text="🇷🇺 Русский", callback_data="lang_ru")
    builder.button(text="🇬🇧 English", callback_data="lang_en")
    builder.button(text="🇮🇷 Форсӣ", callback_data="lang_fa")
    builder.button(text="🇸🇦 Арабӣ", callback_data="lang_ar")
    builder.button(text="🇩🇪 Deutsch", callback_data="lang_de")
    builder.button(text="🇮🇹 Italiano", callback_data="lang_it")
    builder.button(text="🇮🇳 हिन्दी", callback_data="lang_hi")
    builder.button(text="🇨🇳 中文", callback_data="lang_zh")
    builder.adjust(2)
    
    await message.answer("Лутфан, забони худро интихоб кунед:\nPlease select your language:", reply_markup=builder.as_markup())
    await state.set_state(BotStates.waiting_for_language)

@dp.callback_query(F.data.startswith('lang_'), BotStates.waiting_for_language)
async def process_language(callback: types.CallbackQuery, state: FSMContext):
    lang = callback.data.split('_')[1]
    user_id = callback.from_user.id
    username = callback.from_user.username or "NoUsername"
    
    add_user(user_id, username, lang)
    update_user_language(user_id, lang)
    balance = get_balance(user_id)
    
    builder = InlineKeyboardBuilder()
    builder.button(text=TEXTS[lang]['add_ch'], callback_data="add_channel")
    builder.button(text=TEXTS[lang]['get_task'], callback_data="get_task")
    builder.button(text=TEXTS[lang]['wallet'], callback_data="wallet")
    builder.button(text=TEXTS[lang]['adv'], callback_data="advertise")
    builder.button(text=TEXTS[lang]['subs'], callback_data="buy_subs")
    builder.adjust(1)
    
    await callback.message.edit_text(
        TEXTS[lang]['menu'].format(callback.from_user.first_name, balance),
        reply_markup=builder.as_markup()
    )
    await state.clear()
    await callback.answer()

@dp.callback_query(F.data == 'wallet')
async def process_wallet(callback: types.CallbackQuery):
    lang = get_user_language(callback.from_user.id)
    await callback.message.answer(TEXTS[lang].get('wallet_msg', "👛 Ҳамёни шумо"))
    await callback.answer()

@dp.callback_query(F.data == 'advertise')
async def process_advertise(callback: types.CallbackQuery):
    lang = get_user_language(callback.from_user.id)
    await callback.message.answer("📢 " + TEXTS[lang]['adv'])
    await callback.answer()

@dp.callback_query(F.data == 'buy_subs')
async def process_buy_subs(callback: types.CallbackQuery):
    lang = get_user_language(callback.from_user.id)
    await callback.message.answer("👥 " + TEXTS[lang]['subs'])
    await callback.answer()

@dp.callback_query(F.data == 'add_channel')
async def process_add_channel(callback: types.CallbackQuery, state: FSMContext):
    lang = get_user_language(callback.from_user.id)
    await callback.message.answer("Лутфан, линки канали худро фиристед (мисол: @my_channel).\n\n⚠️ Шумо бояд дар он канал админ бошед!")
    await state.set_state(BotStates.waiting_for_channel)
    await callback.answer()

@dp.message(BotStates.waiting_for_channel)
async def save_channel(message: types.Message, state: FSMContext):
    channel_username = message.text.strip()
    if not channel_username.startswith('@'):
        await message.answer("Хато! Линк бояд бо аломати @ оғоз шавад. Мисол: @mychannel")
        return
    try:
        member = await bot.get_chat_member(chat_id=channel_username, user_id=message.from_user.id)
        if member.status not in ['administrator', 'creator']:
            await message.answer("Хато! Шумо дар ин канал админ нестед.")
            await state.clear()
            return
    except Exception:
        await message.answer("Хато! Канал ёфт нашуд ё бот админ нест. Ботро ба канал админ кунед.")
        await state.clear()
        return
    if check_channel_exists(channel_username):
        await message.answer("Ин канал аллакай илова шудааст!")
        await state.clear()
        return
    add_channel(message.from_user.id, channel_username, "Канали корбар")
    await message.answer(f"✅ Канали {channel_username} бомуваффақият илова шуд!")
    await state.clear()

@dp.callback_query(F.data == 'get_task')
async def process_get_task(callback: types.CallbackQuery):
    channel = get_random_channel(callback.from_user.id)
    if not channel:
        await callback.message.answer("Ҳоло вазифаҳо нестанд. Баъдтар тафтиш кунед!")
        await callback.answer()
        return
    channel_username = channel[0]
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ Обуна шудам", callback_data=f"check_sub_{channel_username}")
    builder.button(text="⏭ Гузоштан", callback_data="skip_task")
    await callback.message.answer(f"Вазифаи нав:\nБа канали {channel_username} обуна шавед.\n\nПас аз обуна шудан тугмаи 'Обуна шудам'-ро пахш кунед.", reply_markup=builder.as_markup())
    await callback.answer()

@dp.callback_query(F.data.startswith('check_sub_'))
async def check_subscription(callback: types.CallbackQuery):
    channel_username = callback.data.replace('check_sub_', '')
    try:
        member = await bot.get_chat_member(chat_id=channel_username, user_id=callback.from_user.id)
        if member.status in ['member', 'administrator', 'creator']:
            add_balance(callback.from_user.id, 10)
            await callback.message.answer("✅ Табрик! Шумо 10 балл гирифтед.")
        else:
            await callback.message.answer("❌ Шумо ҳанӯз обуна нашудаед. Лутфан аввал обуна шавед.")
    except Exception:
        await callback.message.answer("Хато ҳангоми тафтиш. Эҳтимол бот дар канал админ нест.")
    await callback.answer()

@dp.callback_query(F.data == 'skip_task')
async def skip_task(callback: types.CallbackQuery):
    await callback.message.answer("Вазифа гузошта шуд. Барои гирифтани вазифаи нав боз 'Гирифтани вазифа'-ро пахш кунед.")
    await callback.answer()

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Бот оғоз шуд...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
