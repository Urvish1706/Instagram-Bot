import customtkinter as ctk
from tkinter import filedialog, messagebox

from bot import InstagramBot
from login import login
from caption import generate_caption
from hashtags import search_hashtag
from upload import upload_media
from engagement import open_profile
from database import init_db, add_activity, get_activity
from scheduler import schedule_post, run_pending

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

bot = InstagramBot()
init_db()

app = ctk.CTk()
app.title("Instagram Bot | Urvish Patel")
app.geometry("950x750")

media_path = ""

def show_status(message):
    status.configure(text=message)

def execute(action, function):
    try:
        result = function()
        add_activity(action, str(result or "Completed"))
        show_status(str(result or "Completed"))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def login_action():
    execute("Login", lambda: login(bot))

def caption_action():
    result = generate_caption(
        topic_entry.get(),
        hashtag_entry.get()
    )

    caption_box.delete("1.0", "end")
    caption_box.insert("1.0", result)
    add_activity("Caption Generated")

def select_media():
    global media_path

    media_path = filedialog.askopenfilename(
        filetypes=[
            ("Media Files", "*.jpg *.jpeg *.png *.mp4")
        ]
    )

    if media_path:
        media_label.configure(text=media_path)

def upload_action():
    execute(
        "Upload Assistant",
        lambda: upload_media(bot, media_path)
    )

def hashtag_action():
    execute(
        "Hashtag Search",
        lambda: search_hashtag(bot, hashtag_entry.get())
    )

def profile_action():
    execute(
        "Profile Search",
        lambda: open_profile(bot, username_entry.get())
    )

def post_reminder():
    messagebox.showinfo(
        "Post Reminder",
        "It's time to publish your Instagram post!"
    )

    add_activity("Post Reminder")

def schedule_action():
    execute(
        "Schedule Post",
        lambda: schedule_post(
            time_entry.get(),
            post_reminder
        )
    )

def scheduler_loop():
    run_pending()
    app.after(1000, scheduler_loop)

def history_action():
    window = ctk.CTkToplevel(app)
    window.title("Activity History")
    window.geometry("700x400")

    box = ctk.CTkTextbox(window)
    box.pack(fill="both", expand=True, padx=15, pady=15)

    for row in get_activity():
        box.insert(
            "end",
            f"{row[3]} | {row[1]} | {row[2]}\n"
        )

    box.configure(state="disabled")

def close_app():
    bot.stop()
    app.destroy()

ctk.CTkLabel(
    app,
    text="INSTAGRAM BOT",
    font=("Arial", 32, "bold"),
    text_color="#E1306C"
).pack(pady=(20, 5))

ctk.CTkLabel(
    app,
    text="Social Media Automation Dashboard"
).pack(pady=5)

frame = ctk.CTkScrollableFrame(app)
frame.pack(fill="both", expand=True, padx=20, pady=10)

ctk.CTkButton(
    frame,
    text="Open Instagram Login",
    command=login_action
).pack(fill="x", padx=20, pady=8)

topic_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Enter caption topic"
)
topic_entry.pack(fill="x", padx=20, pady=5)

hashtag_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Enter hashtag"
)
hashtag_entry.pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Generate Caption",
    command=caption_action
).pack(fill="x", padx=20, pady=5)

caption_box = ctk.CTkTextbox(frame, height=100)
caption_box.pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Select Photo / Video",
    command=select_media
).pack(fill="x", padx=20, pady=5)

media_label = ctk.CTkLabel(
    frame,
    text="No media selected",
    wraplength=700
)
media_label.pack(pady=5)

ctk.CTkButton(
    frame,
    text="Open Upload Assistant",
    command=upload_action
).pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Search Hashtag",
    command=hashtag_action
).pack(fill="x", padx=20, pady=5)

username_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Instagram Username"
)
username_entry.pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Open Instagram Profile",
    command=profile_action
).pack(fill="x", padx=20, pady=5)

time_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Schedule Time (HH:MM)"
)
time_entry.pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Schedule Post Reminder",
    command=schedule_action
).pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Activity History",
    command=history_action
).pack(fill="x", padx=20, pady=5)

ctk.CTkButton(
    frame,
    text="Close Browser",
    fg_color="#B91C1C",
    command=bot.stop
).pack(fill="x", padx=20, pady=5)

status = ctk.CTkLabel(
    app,
    text="System Ready",
    text_color="#22C55E",
    wraplength=850
)
status.pack(pady=10)

ctk.CTkLabel(
    app,
    text="Developed by Urvish Patel © 2026"
).pack(pady=5)

app.protocol("WM_DELETE_WINDOW", close_app)

scheduler_loop()
app.mainloop()