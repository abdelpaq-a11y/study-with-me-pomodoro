import tkinter as tk
import random
root = tk.Tk()
root.title("Study With me  - By Omar-AbdElpaq")
root.geometry("600x500")
root.resizable(False, False)
canvas = tk.Canvas(root, width=600, height=500, highlightthickness=0)
canvas.pack(fill="both", expand=True)
current_mode = "dark"
modes = {
    "dark": {
        "bg_end": "#5a64b4",
        "fg": "white",
        "highlight": "#facc15",
        "accent1": "#a5f3fc",
        "quote_ar": "#facc15",
        "quote_en": "white"
    },
    "light": {
        "bg_end": "#dbeafe",
        "fg": "#1e293b",
        "highlight": "#1d4ed8",
        "accent1": "#0369a1",
        "quote_ar": "#1d4ed8",
        "quote_en": "#0f172a"
    }
}
quotes = [
    ("ركز في حلمك!", "Focus on your dream!"),
    ("ابدأ ولو خطوة!", "Start with one step!"),
    ("وقتك أغلى من الذهب", "Your time is golden."),
    ("﴿إِنَّ مَعَ الْعُسْرِ يُسْرًا﴾", "Indeed, with hardship comes ease."),
    ("﴿فَصَبْرٌ جَمِيلٌ﴾", "So patience is most fitting."),
    ("اطمن.. ربك كبير", "Stay calm... Allah is Greater."),
        ("وَقُل رَّبِّ زِدْنِي عِلْمًا", "And say: My Lord, increase me in knowledge."),
    ("إِنَّ مَعَ الْعُسْرِ يُسْرًا", "Indeed, with hardship comes ease."),
    ("فَاذْكُرُونِي أَذْكُرْكُمْ", "So remember Me; I will remember you."),
    ("إِنَّ اللَّهَ مَعَ الصَّابِرِينَ", "Indeed, Allah is with the patient."),
    ("وَرَتِّلِ الْقُرْآنَ تَرْتِيلًا", "And recite the Qur'an with measured recitation."),
    ("اللَّهُ نُورُ السَّمَاوَاتِ وَالْأَرْضِ", "Allah is the Light of the heavens and the earth."),
    ("إِنَّ اللَّهَ يُحِبُّ الْمُتَوَكِّلِينَ", "Indeed, Allah loves those who rely upon Him."),
    ("وَعَسَى أَن تَكْرَهُوا شَيْئًا وَهُوَ خَيْرٌ لَّكُمْ", "Perhaps you dislike a thing and it is good for you."),
    ("وَاصْبِرْ وَمَا صَبْرُكَ إِلَّا بِاللَّهِ", "And be patient, and your patience is not but through Allah."),
    ("إِنَّ اللَّهَ غَفُورٌ رَّحِيمٌ", "Indeed, Allah is Forgiving and Merciful."),
    ("رَّبَّنَا لَا تُزِغْ قُلُوبَنَا بَعْدَ إِذْ هَدَيْتَنَا", "Our Lord, let not our hearts deviate after You have guided us."),
    ("لَا تَقْنَطُوا مِن رَّحْمَةِ اللَّهِ", "Do not despair of the mercy of Allah."),
    ("قُلْ هُوَ اللَّهُ أَحَدٌ", "Say, He is Allah, [who is] One."),
    ("اللَّهُ الصَّمَدُ", "Allah, the Eternal Refuge."),
    ("لَمْ يَلِدْ وَلَمْ يُولَدْ", "He neither begets nor is born."),
    ("وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ", "Nor is there to Him any equivalent."),
    ("إِنَّهُ عَلِيمٌ بِذَاتِ الصُّدُورِ", "Indeed, He is Knowing of that within the breasts."),
    ("فَإِنَّ مَعَ الْعُسْرِ يُسْرًا", "So, surely with hardship comes ease."),
    ("إِنَّ اللّهَ لا يُغَيِّرُ مَا بِقَوْمٍ", "Indeed, Allah will not change the condition of a people."),
    ("فَسَيَكْفِيكَهُمُ اللَّهُ", "So Allah will suffice you against them."),
    ("إِنَّ رَبِّي قَرِيبٌ مُّجِيبٌ", "Indeed, my Lord is near and responsive."),
    ("إِنَّ رَبَّكَ وَاسِعُ الْمَغْفِرَةِ", "Indeed, your Lord is vast in forgiveness."),
    ("إِنَّ اللَّهَ سَمِيعٌ عَلِيمٌ", "Indeed, Allah is Hearing and Knowing."),
    ("إِنَّ اللّهَ مَعَ الْمُتَّقِينَ", "Indeed, Allah is with the righteous."),
    ("إِنَّ اللّهَ يُحِبُّ الْمُحْسِنِينَ", "Indeed, Allah loves the doers of good."),
    ("إِنَّمَا الْمُؤْمِنُونَ إِخْوَةٌ", "The believers are but brothers."),
    ("وَمَن يَتَّقِ اللَّهَ يَجْعَل لَّهُ مَخْرَجًا", "And whoever fears Allah – He will make for him a way out."),
    ("إِنَّ اللّهَ كَانَ عَلَيْكُمْ رَقِيبًا", "Indeed, Allah is ever, over you, an Observer."),
    ("إِنَّ نَفْسًا لَّن تَمُوتَ إِلَّا بِإِذْنِ اللَّهِ", "No soul will die except by permission of Allah."),
    ("وَمَا تَوْفِيقِي إِلَّا بِاللَّهِ", "My success is not but through Allah."),
    ("وَتَوَكَّلْ عَلَى اللَّهِ", "And put your trust in Allah."),
    ("وَإِنَّكَ لَعَلَى خُلُقٍ عَظِيمٍ", "And indeed, you are of a great moral character."),
    ("وَإِنَّ مَعَ الْعُسْرِ يُسْرًا", "And indeed, with hardship comes ease."),
    ("وَإِنَّ اللَّهَ مَعَ الصَّابِرِينَ", "And indeed, Allah is with the patient."),
    ("وَأَنَّ إِلَى رَبِّكَ الْمُنْتَهَى", "And to your Lord is the finality."),
    ("وَإِنَّكَ لَعَلَىٰ هُدًى مُّسْتَقِيمٍ", "And indeed, you are upon a straight guidance."),
    ("وَإِنَّكَ لَعَلَىٰ خُلُقٍ عَظِيمٍ", "And indeed, you are of a great moral character."),
]
def draw_gradient(mode):
    canvas.delete("gradient")
    for i in range(500):
        if mode == "dark":
            r = int(30 + (i * (90 - 30) / 500))
            g = int(50 + (i * (100 - 50) / 500))
            b = int(100 + (i * (180 - 100) / 500))
        else:
            r = int(220 + (i * (180 - 220) / 500))
            g = int(230 + (i * (200 - 230) / 500))
            b = int(255 + (i * (230 - 255) / 500))
        color = f"#{r:02x}{g:02x}{b:02x}"
        canvas.create_line(0, i, 600, i, fill=color, tags="gradient")
def create_glow_label(text, font, fg, y, tag):
    shadow = tk.Label(canvas, text=text, font=font, fg="black", bg=modes[current_mode]['bg_end'], name=tag+"shadow")
    shadow.place(relx=0.5+0.005, y=y+1, anchor="center")
    label = tk.Label(canvas, text=text, font=font, fg=fg, bg=modes[current_mode]['bg_end'], name=tag)
    label.place(relx=0.5, y=y, anchor="center")
    return label
work_minutes, break_minutes = 25, 5
def update_labels():
    work_label.config(text=f"{work_minutes} min")
    break_label.config(text=f"{break_minutes} min")
def increase_work(): global work_minutes; work_minutes += 1; update_labels()
def decrease_work(): global work_minutes; work_minutes = max(1, work_minutes - 1); update_labels()
def increase_break(): global break_minutes; break_minutes += 1; update_labels()
def decrease_break(): global break_minutes; break_minutes = max(1, break_minutes - 1); update_labels()
timer_running = False
on_break = False
remaining = 0
session_count = 0
label_style = {"font": ("Arial", 12)}
tk.Label(canvas, text="مدة الجلسة", **label_style, fg="white", bg=modes[current_mode]['bg_end'], name="worktext").place(x=80, y=20)
work_label = tk.Label(canvas, text=f"{work_minutes} min", font=("Arial", 14, "bold"), fg=modes[current_mode]['highlight'], bg=modes[current_mode]['bg_end'], name="worklabel")
work_label.place(x=80, y=50)
tk.Button(canvas, text="+", command=increase_work, bg="#0ea5e9", fg="white", width=2).place(x=150, y=45)
tk.Button(canvas, text="-", command=decrease_work, bg="#ef4444", fg="white", width=2).place(x=180, y=45)
tk.Label(canvas, text="مدة الراحة", **label_style, fg="white", bg=modes[current_mode]['bg_end'], name="breaktext").place(x=360, y=20)
break_label = tk.Label(canvas, text=f"{break_minutes} min", font=("Arial", 14, "bold"), fg=modes[current_mode]['accent1'], bg=modes[current_mode]['bg_end'], name="breaklabel")
break_label.place(x=360, y=50)
tk.Button(canvas, text="+", command=increase_break, bg="#0ea5e9", fg="white", width=2).place(x=430, y=45)
tk.Button(canvas, text="-", command=decrease_break, bg="#ef4444", fg="white", width=2).place(x=460, y=45)
timer_label = tk.Label(canvas, text="00:00", font=("Courier", 42), fg="white", bg=modes[current_mode]['bg_end'], name="timer")
timer_label.place(relx=0.5, y=150, anchor="center")
session_label = tk.Label(canvas, text="جلسات منجزة: 0", font=("Arial", 12), fg="#fcd34d", bg=modes[current_mode]['bg_end'], name="session")
session_label.place(relx=0.5, y=200, anchor="center")
quote_ar = create_glow_label("", ("Arial", 16, "bold"), modes[current_mode]["quote_ar"], 255, "quote_ar")
quote_en = create_glow_label("", ("Arial", 13), modes[current_mode]["quote_en"], 285, "quote_en")
def update_quote():
    q = random.choice(quotes)
    quote_ar.config(text=q[0])
    quote_en.config(text=q[1])
    root.after(15000, update_quote)
def update_timer():
    global remaining, timer_running, on_break, session_count
    if timer_running and remaining > 0:
        mins, secs = divmod(remaining, 60)
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        remaining -= 1
        root.after(1000, update_timer)
    elif timer_running and remaining == 0:
        root.bell()
        if not on_break:
            session_count += 1
            session_label.config(text=f"جلسات منجزة: {session_count}")
            on_break = True
            remaining = break_minutes * 60
            timer_label.config(text="راحة!", fg="#22c55e")
        else:
            on_break = False
            remaining = work_minutes * 60
            timer_label.config(text="ابدأ!", fg="white")
        root.after(1000, update_timer)
def start_timer():
    global timer_running, remaining, on_break
    if not timer_running:
        on_break = False
        remaining = work_minutes * 60
        timer_running = True
        update_timer()
def pause_resume_timer():
    global timer_running
    timer_running = not timer_running
    if timer_running:
        update_timer()
def reset_timer():
    global timer_running, remaining, on_break
    timer_running = False
    on_break = False
    remaining = 0
    timer_label.config(text="00:00", fg="white")
def toggle_mode():
    global current_mode
    current_mode = "light" if current_mode == "dark" else "dark"
    colors = modes[current_mode]
    draw_gradient(current_mode)
    for name in ("worktext", "breaktext", "worklabel", "breaklabel", "timer", "session", "quote_ar", "quote_arshadow", "quote_en", "quote_enshadow"):
        widget = root.nametowidget(f".!canvas.{name}")
        widget.config(bg=colors["bg_end"])
        if "quote_ar" in name:
            widget.config(fg=colors["quote_ar"])
        elif "quote_en" in name:
            widget.config(fg=colors["quote_en"])
        elif name == "worklabel":
            widget.config(fg=colors["highlight"])
        elif name == "breaklabel":
            widget.config(fg=colors["accent1"])
        else:
            widget.config(fg=colors["fg"])
btn_y = 360
tk.Button(canvas, text="ابدأ", command=start_timer, bg="#0ea5e9", fg="white", font=("Arial", 12), width=8).place(x=90, y=btn_y)
tk.Button(canvas, text="إيقاف/استئناف", command=pause_resume_timer, bg="#f59e0b", fg="white", font=("Arial", 12), width=14).place(x=200, y=btn_y)
tk.Button(canvas, text="إعادة", command=reset_timer, bg="#ef4444", fg="white", font=("Arial", 12), width=8).place(x=400, y=btn_y)
tk.Button(canvas, text="التالي", command=update_quote, bg="#14b8a6", fg="white", font=("Arial", 12), width=10).place(relx=0.5, y=420, anchor="center")
tk.Button(canvas, text="تبديل الوضع", command=toggle_mode, bg="#6d28d9", fg="white", font=("Arial", 12), width=12).place(relx=0.5, y=460, anchor="center")
draw_gradient(current_mode)
update_quote()
root.mainloop()
