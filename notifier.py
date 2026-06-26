import requests
import os
from datetime import datetime

# Mengambil Webhook URL dari environment variable (agar lebih aman di Cloud)
# Atau Anda bisa langsung paste URL Anda di dalam tanda kutip di bawah ini
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "https://discord.com/api/webhooks/1519962506238492722/5QU1jUuPEvW1ncm1nS4Mt0uHdH61gmse7DsFlR-Cm7jDaq538FyffqrVHWOsXlhW2tFn")

def send_notification():
    # Desain pesan notifikasi Anda di sini
    data = {
        "username": "Grow A Garden Notifier",
        "avatar_url": "https://i.imgur.com/YOUR_IMAGE_URL.png", # Opsional: Link gambar profil bot
        "content": "🌱 **Waktunya Mengecek Kebun!**\nJangan lupa untuk menyiram tanaman dan memanen hasil 'Grow A Garden' kamu sekarang!",
        "embeds": [
            {
                "title": "Status Update",
                "description": f"Notifikasi otomatis dikirim pada: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                "color": 3066993 # Warna hex untuk hijau
            }
        ]
    }

    response = requests.post(WEBHOOK_URL, json=data)
    
    if response.status_code == 204:
        print("Notifikasi berhasil dikirim ke Discord!")
    else:
        print(f"Gagal mengirim notifikasi. Status: {response.status_code}, Response: {response.text}")

if __name__ == "__main__":
    send_notification()
