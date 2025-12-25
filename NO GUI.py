import time
import random
import os

# بيانات المؤقت
work_minutes = 25
break_minutes = 5
session_count = 0

# اقتباسات تحفيزية
quotes = [
    ("ركز في حلمك!", "Focus on your dream!"),
    ("ابدأ ولو خطوة!", "Start with one step!"),
    ("وقتك أغلى من الذهب", "Your time is golden."),
    ("﴿إِنَّ مَعَ الْعُسْرِ يُسْرًا﴾", "Indeed, with hardship comes ease."),
    ("اطمن.. ربك كبير", "Stay calm... Allah is Greater."),
    ("وَقُل رَّبِّ زِدْنِي عِلْمًا", "And say: My Lord, increase me in knowledge."),
    ("إِنَّ رَبَّكَ وَاسِعُ الْمَغْفِرَةِ", "Indeed, your Lord is vast in forgiveness."),
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def show_quote():
    ar, en = random.choice(quotes)
    print(f"\n💡 {ar}\n➡️  {en}\n")

def countdown(minutes, label):
    total_seconds = minutes * 60
    for remaining in range(total_seconds, 0, -1):
        mins, secs = divmod(remaining, 60)
        print(f"\r⏳ {label}: {mins:02d}:{secs:02d}", end="")
        time.sleep(1)
    print(f"\r⏰ {label} انتهى!{' ' * 20}")

def start_session():
    global session_count
    while True:
        clear()
        print(f"📚 جلسة رقم {session_count + 1}")
        show_quote()
        countdown(work_minutes, "وقت المذاكرة")
        session_count += 1
        print(f"✅ عدد الجلسات المنجزة: {session_count}")
        countdown(break_minutes, "وقت الراحة")
        input("\n🔁 اضغط Enter لبدء جلسة جديدة أو Ctrl+C للخروج...")

if __name__ == "__main__":
    try:
        start_session()
    except KeyboardInterrupt:
        print("\n📴 تم الإنهاء، بالتوفيق يا بطل 💪")
