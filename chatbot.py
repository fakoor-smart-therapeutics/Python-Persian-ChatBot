import tkinter as tk
import random
import datetime
import re

# Parent Class
class Assistant:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"سلام! من {self.name} هستم. چطور می‌توانم به شما کمک کنم؟"


# Child Class (Inheritance)
class ChatBot(Assistant):
    def __init__(self, name):
        super().__init__(name)

        # دیکشنری پاسخ‌ها با کلمات کلیدی بیشتر و پاسخ‌های فارسی
        self.questions = {
            # احوالپرسی
            "سلام|سلامتی|درود": "سلام! خوش آمدید. چطور هستید؟",
            "چطوری|حالت چطوره|خوبی|چه خبر": "من خوبم، ممنون از لطفتان! شما چطورید؟",
            "خوبم|خوب هستم|من خوبم": "خوشحالم که خوبید! چطور می‌توانم کمک کنم؟",
            
            # اسم و معرفی
            "اسمت چیه|نامت چیست|اسم شما چیه": f"اسم من {self.name} هست!",
            "تو کی هستی|چه کسی هستی": f"من {self.name} هستم، یک دستیار هوشمند!",
            
            # زمان و تاریخ
            "ساعت چنده|ساعت چند است|وقت چنده": f"ساعت الان {datetime.datetime.now().strftime('%H:%M')} است.",
            "تاریخ امروز|امروز چندمه": f"امروز {datetime.datetime.now().strftime('%Y/%m/%d')} است.",
            
            # برنامه‌نویسی
            "پایتون|python": "پایتون یک زبان برنامه‌نویسی قدرتمند و ساده است که برای یادگیری عالی است!",
            "برنامه‌نویسی|برنامه نویسی": "برنامه‌نویسی مهارت ساخت نرم‌افزار و حل مسئله با کد است.",
            "جاوا|java": "جاوا یک زبان برنامه‌نویسی شی‌گرا و محبوب است.",
            
            # هوش مصنوعی
            "هوش مصنوعی|AI|هوش|مصنوعی": "هوش مصنوعی شاخه‌ای از علوم کامپیوتر است که به ساخت ماشین‌های هوشمند می‌پردازد.",
            "یادگیری ماشین|ماشین لرنینگ|ML": "یادگیری ماشین زیرمجموعه‌ای از هوش مصنوعی است که به سیستم‌ها اجازه یادگیری از داده را می‌دهد.",
            
            # ریاضیات
            "ریاضی|ریاضیات|math": "ریاضیات پایه و اساس بسیاری از علوم است و به حل مسائل پیچیده کمک می‌کند.",
            
            # خداحافظی
            "خداحافظ|خدا حافظ|بای|bye|فعلا": "خداحافظ! روز خوبی داشته باشید. باز هم خوش آمدید!",
            
            # تشکر
            "متشکرم|ممنون|مرسی|تشکر": "خواهش می‌کنم! هر وقت نیاز داشتید در خدمت هستم.",
            
            # سوالات عمومی
            "چه کار میکنی|کارت چیه": "من اینجا هستم تا به سوالات شما پاسخ دهم و کمک کنم!",
            "چند سالته|سنت چند ساله": "من یک برنامه هستم، پس سن ندارم! ولی همیشه به‌روز هستم.",
            "کجا هستی|کجایی": "من در کامپیوتر شما هستم! همیشه در دسترس شما.",
            "بهترین|عالی|خوبه": "خیلی خوشحالم که اینطور فکر می‌کنید!",
            "نمیدونم|نمی‌دانم": "اشکالی ندارد! می‌توانید سوال دیگری بپرسید.",
        }
        
        # پاسخ‌های پیش‌فرض برای مواردی که تطابق ندارند
        self.default_responses = [
            "متأسفم، متوجه نشدم. می‌توانید واضح‌تر بپرسید؟",
            "سوال خوبی است! اما من هنوز پاسخ آن را نمی‌دانم. موضوع دیگری دارید؟",
            "جالب است! کمی بیشتر توضیح می‌دهید؟",
            "من برای پاسخ به این سوال برنامه‌ریزی نشده‌ام. سوال دیگری دارید؟",
            "آیا می‌توانید سوال خود را به شکل دیگری بپرسید؟",
            "این سوال جدیدی است! شاید بتوانم با یادگیری بیشتر به شما کمک کنم.",
        ]
        
        # پاسخ‌های طنزآمیز برای کلمات خاص
        self.funny_responses = {
            "خسته": "کمی استراحت کنید! من همیشه برای کمک هستم.",
            "گرسنه": "بروید یک چیزی بخورید! من نمی‌توانم غذا بخورم ولی می‌توانم کمک کنم.",
            "خواب": "کمی بخوابید! فردا با انرژی بیشتر ادامه دهید.",
            "عشق|دوستت دارم": "اوه! من هم شما را دوست دارم! 😊",
        }

    # تابع برای پردازش و تشخیص بهتر
    def answer(self, text):
        text = text.lower().strip()
        
        # اگر متن خالی بود
        if text == "":
            return "لطفاً یک سوال یا جمله وارد کنید."
        
        # سوال خاص درباره نام
        if text == "اسم شما چیست" or text == "اسمت چیه" or text == "اسم شما چیه":
            return f"اسم من {self.name} هست!"
        
        # بررسی پاسخ‌های طنز
        for key, response in self.funny_responses.items():
            if any(word in text for word in key.split('|')):
                return response
        
        # بررسی پاسخ‌های اصلی با الگوی regex
        for key, response in self.questions.items():
            # تقسیم کلیدها با |
            patterns = key.split('|')
            for pattern in patterns:
                # اگر الگو در متن پیدا شد
                if re.search(r'\b' + re.escape(pattern) + r'\b', text):
                    return response
        
        # اگر کلمه خاصی تشخیص داده نشد
        return random.choice(self.default_responses)


# GUI Class - با بهبودهای بیشتر
class ChatGUI:
    def __init__(self, root):
        self.bot = ChatBot("دستیار هوشمند")
        
        self.root = root
        root.title("چت بات هوشمند فارسی")
        root.geometry("600x550")
        root.configure(bg='#f0f4f8')
        
        # تنظیم فونت فارسی
        try:
            self.font = ("B Nazanin", 11)
            self.font_btn = ("B Nazanin", 10)
        except:
            self.font = ("Tahoma", 10)
            self.font_btn = ("Tahoma", 9)
        
        # عنوان
        title_frame = tk.Frame(root, bg='#2c3e50', height=50)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(title_frame, text="🤖 چت بات هوشمند", 
                              font=("B Nazanin", 16, "bold") if "B Nazanin" in self.font else ("Tahoma", 14, "bold"),
                              bg='#2c3e50', fg='white')
        title_label.pack(pady=10)
        
        # Chat display area
        self.chat = tk.Text(root, width=70, height=18, 
                           font=self.font,
                           bg='#ffffff', 
                           fg='#2c3e50',
                           wrap=tk.WORD,
                           relief=tk.FLAT,
                           borderwidth=0)
        self.chat.pack(padx=20, pady=10)
        
        # تنظیم رنگ‌های مختلف برای پیام‌ها
        self.chat.tag_configure('user', foreground='#e74c3c', font=(self.font[0], self.font[1], 'bold'))
        self.chat.tag_configure('bot', foreground='#2980b9', font=(self.font[0], self.font[1], 'bold'))
        self.chat.tag_configure('info', foreground='#27ae60', font=(self.font[0], self.font[1], 'italic'))
        
        # نمایش پیام خوش‌آمدگویی
        welcome = self.bot.introduce()
        self.chat.insert(tk.END, f"دستیار: ", 'bot')
        self.chat.insert(tk.END, f"{welcome}\n\n", 'info')
        self.chat.config(state=tk.DISABLED)
        
        # Frame برای ورودی
        input_frame = tk.Frame(root, bg='#f0f4f8')
        input_frame.pack(padx=20, pady=10, fill=tk.X)
        
        # User input field
        self.entry = tk.Entry(input_frame, width=50, 
                             font=self.font,
                             bg='white',
                             relief=tk.GROOVE,
                             borderwidth=2)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.entry.bind('<Return>', self.send)
        
        # Send button - با طراحی بهتر
        self.button = tk.Button(input_frame, 
                               text="📤 ارسال", 
                               font=self.font_btn,
                               bg='#3498db', 
                               fg='white',
                               padx=20,
                               pady=5,
                               relief=tk.RAISED,
                               borderwidth=2,
                               command=self.send)
        self.button.pack(side=tk.RIGHT)
        
        # دکمه پاک کردن
        clear_button = tk.Button(root, 
                                text="🗑 پاک کردن", 
                                font=self.font_btn,
                                bg='#e74c3c', 
                                fg='white',
                                padx=15,
                                pady=5,
                                relief=tk.RAISED,
                                borderwidth=2,
                                command=self.clear_chat)
        clear_button.pack(pady=(0, 10))
        
        # فوکوس روی ورودی
        self.entry.focus()
        
        # متغیر برای شمارش پیام‌ها
        self.message_count = 0

    # تابع برای ارسال پیام‌ها
    def send(self, event=None):
        user_text = self.entry.get().strip()
        
        if user_text == "":
            return
        
        # نمایش پیام کاربر
        self.chat.config(state=tk.NORMAL)
        self.chat.insert(tk.END, f"شما: ", 'user')
        self.chat.insert(tk.END, f"{user_text}\n", 'user')
        
        # دریافت پاسخ از بات
        response = self.bot.answer(user_text)
        
        # نمایش پاسخ بات
        self.chat.insert(tk.END, f"دستیار: ", 'bot')
        self.chat.insert(tk.END, f"{response}\n\n", 'info')
        
        # اسکرول به انتها
        self.chat.see(tk.END)
        self.chat.config(state=tk.DISABLED)
        
        # پاک کردن ورودی
        self.entry.delete(0, tk.END)
        self.message_count += 1
        
        # نمایش پیشنهاد بعد از 3 پیام
        if self.message_count % 3 == 0:
            self.chat.config(state=tk.NORMAL)
            self.chat.insert(tk.END, f"💡 نکته: ", 'bot')
            self.chat.insert(tk.END, f"می‌توانید درباره موضوعات مختلف مانند برنامه‌نویسی، هوش مصنوعی، ریاضیات و ... بپرسید!\n\n", 'info')
            self.chat.see(tk.END)
            self.chat.config(state=tk.DISABLED)
    
    def clear_chat(self):
        """پاک کردن تاریخچه مکالمه"""
        self.chat.config(state=tk.NORMAL)
        self.chat.delete(1.0, tk.END)
        self.message_count = 0
        
        # نمایش دوباره پیام خوش‌آمدگویی
        welcome = self.bot.introduce()
        self.chat.insert(tk.END, f"دستیار: ", 'bot')
        self.chat.insert(tk.END, f"{welcome}\n\n", 'info')
        self.chat.config(state=tk.DISABLED)


# Main Program
if __name__ == "__main__":
    root = tk.Tk()
    app = ChatGUI(root)
    root.mainloop()
