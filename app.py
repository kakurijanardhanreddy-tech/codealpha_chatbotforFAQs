# ── IMPORTS ───────────────────────────────────────────────────
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
from chatbot import get_best_match

# ── COLORS & FONTS ────────────────────────────────────────────
BG_COLOR        = "#1a1a2e"
CHAT_BG         = "#16213e"
USER_BUBBLE     = "#667eea"
BOT_BUBBLE      = "#0f3460"
TEXT_COLOR      = "#ffffff"
INPUT_BG        = "#16213e"
BUTTON_COLOR    = "#667eea"
FONT_NORMAL     = ("Segoe UI", 11)
FONT_BOLD       = ("Segoe UI", 11, "bold")
FONT_SMALL      = ("Segoe UI", 9)
FONT_TITLE      = ("Segoe UI", 14, "bold")


# ── MAIN APP CLASS ────────────────────────────────────────────
class ChatbotApp:

    def __init__(self, root):
        self.root = root
        self.root.title("🛒 E-Commerce FAQ Chatbot")
        self.root.geometry("500x680")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        self.build_ui()
        self.show_welcome_message()


    # ── BUILD THE UI ──────────────────────────────────────────
    def build_ui(self):

        # ── HEADER ────────────────────────────────────────────
        header = tk.Frame(self.root, bg=USER_BUBBLE, pady=14)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="🛒 E-Commerce FAQ Chatbot",
            font=FONT_TITLE,
            bg=USER_BUBBLE,
            fg=TEXT_COLOR
        ).pack()

        tk.Label(
            header,
            text="Ask me anything about your orders, payments & more",
            font=FONT_SMALL,
            bg=USER_BUBBLE,
            fg="#d0d8ff"
        ).pack()

        # ── CHAT AREA ──────────────────────────────────────────
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            bg=CHAT_BG,
            fg=TEXT_COLOR,
            font=FONT_NORMAL,
            state=tk.DISABLED,
            padx=10,
            pady=10,
            bd=0,
            cursor="arrow"
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # ── CONFIGURE TEXT TAGS (for colors) ──────────────────
        self.chat_area.tag_config("user_name",  foreground="#a0a8ff", font=FONT_BOLD)
        self.chat_area.tag_config("user_msg",   foreground="#ffffff", font=FONT_NORMAL)
        self.chat_area.tag_config("bot_name",   foreground="#667eea", font=FONT_BOLD)
        self.chat_area.tag_config("bot_msg",    foreground="#d0d8ff", font=FONT_NORMAL)
        self.chat_area.tag_config("timestamp",  foreground="#555577", font=FONT_SMALL)
        self.chat_area.tag_config("divider",    foreground="#2a2a4a", font=FONT_SMALL)

        # ── SUGGESTIONS ROW ───────────────────────────────────
        suggest_frame = tk.Frame(self.root, bg=BG_COLOR)
        suggest_frame.pack(fill=tk.X, padx=10, pady=(0, 6))

        suggestions = ["Track order", "Return product", "Payment methods", "Cancel order"]

        for s in suggestions:
            btn = tk.Button(
                suggest_frame,
                text=s,
                font=("Segoe UI", 9),
                bg=BOT_BUBBLE,
                fg="#a0a8ff",
                bd=0,
                padx=8,
                pady=4,
                cursor="hand2",
                command=lambda text=s: self.use_suggestion(text)
            )
            btn.pack(side=tk.LEFT, padx=3)

        # ── INPUT ROW ─────────────────────────────────────────
        input_frame = tk.Frame(self.root, bg=BG_COLOR, pady=10)
        input_frame.pack(fill=tk.X, padx=10)

        self.input_field = tk.Entry(
            input_frame,
            font=FONT_NORMAL,
            bg=INPUT_BG,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            bd=0,
            relief=tk.FLAT
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10, padx=(10, 8))
        self.input_field.bind("<Return>", lambda e: self.send_message())

        send_btn = tk.Button(
            input_frame,
            text="Send ➤",
            font=FONT_BOLD,
            bg=BUTTON_COLOR,
            fg=TEXT_COLOR,
            bd=0,
            padx=14,
            pady=8,
            cursor="hand2",
            command=self.send_message
        )
        send_btn.pack(side=tk.RIGHT)


    # ── WELCOME MESSAGE ───────────────────────────────────────
    def show_welcome_message(self):
        welcome = (
            "Hello! 👋 I am your E-Commerce Assistant.\n"
            "I can help you with orders, returns, payments and more!\n"
            "Type your question below or use the quick suggestions. 😊"
        )
        self.display_message("Bot", welcome, is_bot=True)


    # ── SEND MESSAGE ──────────────────────────────────────────
    def send_message(self):
        user_input = self.input_field.get().strip()

        if not user_input:
            return

        # display user message
        self.display_message("You", user_input, is_bot=False)

        # clear input field
        self.input_field.delete(0, tk.END)

        # show typing indicator
        self.show_typing()

        # get bot response after 800ms delay (feels natural)
        self.root.after(800, lambda: self.show_response(user_input))


    # ── SHOW BOT RESPONSE ─────────────────────────────────────
    def show_response(self, user_input):
        # remove typing indicator
        self.remove_typing()

        # get answer from chatbot logic
        answer = get_best_match(user_input)

        # display bot message
        self.display_message("Bot", answer, is_bot=True)


    # ── DISPLAY MESSAGE IN CHAT ───────────────────────────────
    def display_message(self, sender, message, is_bot):
        self.chat_area.config(state=tk.NORMAL)

        time_now = datetime.now().strftime("%I:%M %p")

        if is_bot:
            self.chat_area.insert(tk.END, "🤖 Bot\n", "bot_name")
            self.chat_area.insert(tk.END, message + "\n", "bot_msg")
        else:
            self.chat_area.insert(tk.END, "👤 You\n", "user_name")
            self.chat_area.insert(tk.END, message + "\n", "user_msg")

        self.chat_area.insert(tk.END, f"{time_now}\n\n", "timestamp")

        self.chat_area.config(state=tk.DISABLED)

        # auto scroll to bottom
        self.chat_area.yview(tk.END)


    # ── TYPING INDICATOR ──────────────────────────────────────
    def show_typing(self):
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, "🤖 Bot is typing...\n\n", "timestamp")
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.yview(tk.END)

    def remove_typing(self):
        self.chat_area.config(state=tk.NORMAL)
        content = self.chat_area.get("1.0", tk.END)
        content = content.replace("🤖 Bot is typing...\n\n", "")
        self.chat_area.delete("1.0", tk.END)
        self.chat_area.insert("1.0", content)
        self.chat_area.config(state=tk.DISABLED)


    # ── SUGGESTION BUTTONS ────────────────────────────────────
    def use_suggestion(self, text):
        self.input_field.delete(0, tk.END)
        self.input_field.insert(0, text)
        self.send_message()


# ── RUN THE APP ───────────────────────────────────────────────
if __name__ == '__main__':
    root = tk.Tk()
    app  = ChatbotApp(root)
    root.mainloop()