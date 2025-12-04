# chatbot.py — Versi Mock (Ringan & Cocok untuk Deploy)
import random

class SimpleChatbot:
    def __init__(self):
        print("✅ Chatbot mock siap! (Tidak pakai model berat)")

    def respond(self, user_input):
        # Daftar respons acak — empatik & menenangkan
        responses = [
            "Aku di sini untukmu. Mau cerita lebih banyak?",
            "Perasaanmu valid. Tidak apa-apa merasa begini.",
            "Istirahat sebentar, ya? Kamu layak merasa tenang.",
            "Setiap hari adalah kesempatan baru. Kamu kuat.",
            "Terima kasih sudah berani bicara. Aku mendengarkan.",
            "Kalau kamu butuh waktu sendiri, itu juga wajar.",
            "Kamu tidak sendiri. Banyak orang peduli padamu."
        ]
        return random.choice(responses)

# Inisialisasi global
chatbot = SimpleChatbot()