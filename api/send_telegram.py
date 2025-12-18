from telethon import TelegramClient
import asyncio
import random
from datetime import datetime

# ====== KONFIGURASI ======
api_id = 34391297
api_hash = "ee091f33f693c0964efcb19e34fd5703"
session_name = "/tmp/session_tele_user"  # Vercel hanya bisa write ke /tmp

GROUP_IDS = [
    -1002658447462,  # InfoFreebet4D
    -1002255700000,  # SITUSLINKGACOR4D
    -1001428379167,  # kolabjitu
    -1001706294440,  # infogratisanfreebet
    -1002072882843,  # infobonusantiribet
    -1001352580530,  # tokelauvvip
    -1001662248944,  # freechip
    -1002038560278,  # grup_freebet
    -1001662248944,  # cebanFree
    -1001764400714,  # sharefreebetgratis
    -1001684579817   # apajalah88
]

MESSAGES = [
    "🔥 GRATISAN LAGI DIBUKA 🔥\nYang nanya free? 👉 Sudah tersedia di BIO\nTanpa deposit\nLangsung klaim\nGas cek bio sekarang 💥",
    "🎁 INFO FREEBET HARI INI 🎁\nGratis tanpa deposit, langsung klaim di BIO!\nKesempatan terbatas ⚡",
    "⚡ PROMO GRATIS ⚡\nSudah ada di BIO, jangan sampai kelewatan\nLangsung klaim sekarang!"
]

LOG_FILE = "/tmp/log_telegram.txt"

# ====== Fungsi utama ======
async def send_messages():
    async with TelegramClient(session_name, api_id, api_hash) as client:
        for group_id in GROUP_IDS:
            try:
                message = random.choice(MESSAGES)
                await client.send_message(group_id, message)
                log_text = f"{datetime.now()} - Berhasil kirim ke {group_id}"
                print(log_text)
                with open(LOG_FILE, "a") as f:
                    f.write(log_text + "\n")
            except Exception as e:
                log_text = f"{datetime.now()} - Gagal kirim ke {group_id}: {e}"
                print(log_text)
                with open(LOG_FILE, "a") as f:
                    f.write(log_text + "\n")

# ====== Handler Vercel ======
async def handler(request, response):
    await send_messages()
    return {"status": "success", "message": "Pesan terkirim!"}

# Vercel Python API kompatibel dengan FastAPI style
# Minimal wrapper untuk Vercel
from typing import Any
from vercel import Response

async def __vercel_handler__(request: Any) -> Response:
    await send_messages()
    return Response({"status": "success"}, status=200)
