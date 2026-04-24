import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import re
import random
import string
import hashlib

# ---(Theming) ---
BG_COLOR = "#2e2e2e"
FG_COLOR = "#ffffff"
ACCENT_COLOR = "#00e676"
SEC_COLOR = "#29b6f6"
FRAME_BG = "#3e3e3e"
FONT_MAIN = ("Segoe UI", 10)
FONT_HEADER = ("Segoe UI", 12, "bold")
FONT_CODE = ("Consolas", 10)

class CyberSecuritySuite:
    def __init__(self, root):
        self.root = root
        self.root.title("CyberSecurity Final Project | Secure Tool")
        self.root.geometry("900x780") 
        self.root.resizable(True, True)
        self.root.configure(bg=BG_COLOR)

        self.setup_styles()

        # العنوان
        header_frame = tk.Frame(root, bg=BG_COLOR)
        header_frame.pack(fill="x", pady=15)
        tk.Label(header_frame, text="🔒 Information Security", font=("Segoe UI", 18, "bold"), bg=BG_COLOR, fg=ACCENT_COLOR).pack()
        tk.Label(header_frame, text="Comprehensive Password Analysis & Steganography Tool", font=("Segoe UI", 10), bg=BG_COLOR, fg="#b0bec5").pack()

        # التبويبات
        self.tab_control = ttk.Notebook(root)
        
        self.tab1 = ttk.Frame(self.tab_control)
        self.tab2 = ttk.Frame(self.tab_control)
        self.tab3 = ttk.Frame(self.tab_control)
        self.tab4 = ttk.Frame(self.tab_control)
        
        self.tab_control.add(self.tab1, text=' 🛡️ Security Analyzer ')
        self.tab_control.add(self.tab2, text=' 🔑 Password Gen ')
        self.tab_control.add(self.tab3, text=' 🖼️ Hide (Encoder) ')
        self.tab_control.add(self.tab4, text=' 👁️ Reveal (Decoder) ')
        self.tab_control.pack(expand=1, fill="both", padx=10, pady=10)

        self.setup_tester_tab()
        self.setup_generator_tab()
        self.setup_encoder_tab()
        self.setup_decoder_tab()

        tk.Label(root, text="Created by: Mohammad Falah | 3230601020", bg=BG_COLOR, fg="#757575", font=("Segoe UI", 8)).pack(pady=5)

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("TFrame", background=BG_COLOR)
        style.configure("TNotebook", background=BG_COLOR, borderwidth=0)
        style.configure("TNotebook.Tab", background="#424242", foreground="white", padding=[10, 5], font=FONT_MAIN)
        style.map("TNotebook.Tab", background=[("selected", ACCENT_COLOR)], foreground=[("selected", "black")])
        
        style.configure("TLabelframe", background=FRAME_BG, foreground=ACCENT_COLOR, borderwidth=2)
        style.configure("TLabelframe.Label", background=FRAME_BG, foreground=ACCENT_COLOR, font=FONT_HEADER)
        
        style.configure("TLabel", background=FRAME_BG, foreground="white", font=FONT_MAIN)
        style.configure("Header.TLabel", font=FONT_HEADER, foreground=SEC_COLOR)
        
        style.configure("TButton", background=SEC_COLOR, foreground="black", font=("Segoe UI", 10, "bold"), borderwidth=0)
        style.map("TButton", background=[('active', ACCENT_COLOR)])
        
        style.configure("TCheckbutton", background=FRAME_BG, foreground="white", font=FONT_MAIN)
        style.map("TCheckbutton", background=[('active', FRAME_BG)])

        style.configure("Red.Horizontal.TProgressbar", background="#ff5252", troughcolor="#222222", bordercolor="#222222", lightcolor="#ff5252", darkcolor="#ff5252")
        style.configure("Orange.Horizontal.TProgressbar", background="#ffab40", troughcolor="#222222", bordercolor="#222222", lightcolor="#ffab40", darkcolor="#ffab40")
        style.configure("Yellow.Horizontal.TProgressbar", background="#ffd740", troughcolor="#222222", bordercolor="#222222", lightcolor="#ffd740", darkcolor="#ffd740")
        style.configure("LGreen.Horizontal.TProgressbar", background="#69f0ae", troughcolor="#222222", bordercolor="#222222", lightcolor="#69f0ae", darkcolor="#69f0ae")
        style.configure("Green.Horizontal.TProgressbar", background=ACCENT_COLOR, troughcolor="#222222", bordercolor="#222222", lightcolor=ACCENT_COLOR, darkcolor=ACCENT_COLOR)

    # ================= TAB 1: TESTER =================
    def setup_tester_tab(self):
        container = ttk.Frame(self.tab1)
        container.pack(fill="both", expand=True, padx=20, pady=20)

        left_frame = ttk.LabelFrame(container, text=" Input & Analysis ", padding=15)
        left_frame.pack(side="top", fill="x", pady=(0, 10))

        ttk.Label(left_frame, text="Enter Password to Test:", style="Header.TLabel").pack(anchor="w")
        self.pass_entry = ttk.Entry(left_frame, font=("Consolas", 14), show="*")
        self.pass_entry.pack(fill="x", pady=(10, 5))
        self.pass_entry.bind("<KeyRelease>", self.analyze_password)

        self.show_pass_var = tk.BooleanVar()
        self.chk_show_pass = ttk.Checkbutton(left_frame, text="Show Password", variable=self.show_pass_var, command=self.toggle_password_visibility)
        self.chk_show_pass.pack(anchor="w", pady=(0, 10))

        ttk.Label(left_frame, text="Security Level:").pack(anchor="w")
        self.progress = ttk.Progressbar(left_frame, orient="horizontal", length=100, mode="determinate")
        self.progress.pack(fill="x", pady=5)
        self.result_label = tk.Label(left_frame, text="Waiting for input...", font=("Segoe UI", 12, "bold"), bg=FRAME_BG, fg="gray")
        self.result_label.pack(pady=5)

        hash_frame = ttk.LabelFrame(container, text=" Cryptographic Hashes ", padding=15)
        hash_frame.pack(side="bottom", fill="both", expand=True)
        
        grid_frame = tk.Frame(hash_frame, bg=FRAME_BG)
        grid_frame.pack(fill="x")

        tk.Label(grid_frame, text="MD5:", font=("Consolas", 10, "bold"), bg=FRAME_BG, fg=SEC_COLOR).grid(row=0, column=0, sticky="w", pady=5)
        self.lbl_md5 = tk.Entry(grid_frame, font=FONT_CODE, bg="#222", fg="#00ff00", relief="flat", highlightthickness=1, highlightbackground="gray")
        self.lbl_md5.grid(row=0, column=1, sticky="ew", padx=10, ipady=3)

        tk.Label(grid_frame, text="SHA-256:", font=("Consolas", 10, "bold"), bg=FRAME_BG, fg=SEC_COLOR).grid(row=1, column=0, sticky="w", pady=5)
        self.lbl_sha256 = tk.Entry(grid_frame, font=FONT_CODE, bg="#222", fg="#00ff00", relief="flat", highlightthickness=1, highlightbackground="gray")
        self.lbl_sha256.grid(row=1, column=1, sticky="ew", padx=10, ipady=3)
        grid_frame.columnconfigure(1, weight=1)

    def toggle_password_visibility(self):
        if self.show_pass_var.get():
            self.pass_entry.config(show="")
        else:
            self.pass_entry.config(show="*")

    def analyze_password(self, event=None):
        password = self.pass_entry.get()
        if password:
            self.lbl_md5.delete(0, tk.END); self.lbl_md5.insert(0, hashlib.md5(password.encode()).hexdigest())
            self.lbl_sha256.delete(0, tk.END); self.lbl_sha256.insert(0, hashlib.sha256(password.encode()).hexdigest())
        else:
            self.lbl_md5.delete(0, tk.END); self.lbl_sha256.delete(0, tk.END)

        n = len(password)
        score = 0
        if n >= 8: score += 1
        if n >= 12: score += 1
        if re.search(r"[a-z]", password): score += 1
        if re.search(r"[A-Z]", password): score += 1
        if re.search(r"[0-9]", password): score += 1
        if re.search(r"[@$!%*?&_]", password): score += 1
        
        style_name = "Horizontal.TProgressbar"

        if n == 0:
            self.result_label.config(text="Waiting...", fg="gray")
            self.progress['value'] = 0
            self.progress.configure(style=style_name)
        elif n < 6:
            self.result_label.config(text="⚠️ VERY WEAK", fg="#ff5252") 
            self.progress['value'] = 15
            self.progress.configure(style="Red.Horizontal.TProgressbar")
        elif score < 3:
            self.result_label.config(text="⚠️ WEAK", fg="#ffab40") 
            self.progress['value'] = 35
            self.progress.configure(style="Orange.Horizontal.TProgressbar")
        elif score < 5:
            self.result_label.config(text="⚠️ MEDIUM", fg="#ffd740") 
            self.progress['value'] = 60
            self.progress.configure(style="Yellow.Horizontal.TProgressbar")
        elif score < 6:
            self.result_label.config(text="✅ STRONG", fg="#69f0ae") 
            self.progress['value'] = 85
            self.progress.configure(style="LGreen.Horizontal.TProgressbar")
        else:
            self.result_label.config(text="🔒 VERY STRONG", fg=ACCENT_COLOR) 
            self.progress['value'] = 100
            self.progress.configure(style="Green.Horizontal.TProgressbar")

    # ================= TAB 2: GENERATOR =================
    def setup_generator_tab(self):
        container = ttk.Frame(self.tab2)
        container.pack(fill="both", expand=True, padx=40, pady=20)

        opts_frame = ttk.LabelFrame(container, text=" Configuration ", padding=20)
        opts_frame.pack(fill="x", pady=10)

        top_box = tk.Frame(opts_frame, bg=FRAME_BG)
        top_box.pack(fill="x", pady=5)
        ttk.Label(top_box, text="Password Length:", style="Header.TLabel").pack(side="left")
        self.len_val_label = tk.Label(top_box, text="12", bg=FRAME_BG, fg=ACCENT_COLOR, font=("Arial", 14, "bold"))
        self.len_val_label.pack(side="right")
        
        self.len_var = tk.IntVar(value=12)
        scale = ttk.Scale(opts_frame, from_=6, to_=64, variable=self.len_var, orient="horizontal", command=self.update_gen_label)
        scale.pack(fill="x", pady=5)

        chk_frame = tk.Frame(opts_frame, bg=FRAME_BG)
        chk_frame.pack(fill="x", pady=10)
        self.use_upper = tk.BooleanVar(value=True)
        self.use_lower = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_special = tk.BooleanVar(value=True)

        ttk.Checkbutton(chk_frame, text="A-Z (Uppercase)", variable=self.use_upper).grid(row=0, column=0, sticky="w", padx=20)
        ttk.Checkbutton(chk_frame, text="a-z (Lowercase)", variable=self.use_lower).grid(row=0, column=1, sticky="w", padx=20)
        ttk.Checkbutton(chk_frame, text="0-9 (Digits)", variable=self.use_digits).grid(row=1, column=0, sticky="w", padx=20, pady=5)
        ttk.Checkbutton(chk_frame, text="@#$ (Symbols)", variable=self.use_special).grid(row=1, column=1, sticky="w", padx=20, pady=5)

        action_frame = ttk.LabelFrame(container, text=" Result ", padding=20)
        action_frame.pack(fill="x", pady=10)

        ttk.Button(action_frame, text="⚡ GENERATE PASSWORD", command=self.generate_pass).pack(fill="x", pady=5)
        self.gen_entry = ttk.Entry(action_frame, font=("Consolas", 16), justify="center")
        self.gen_entry.pack(fill="x", pady=10)
        ttk.Button(action_frame, text="📋 Copy to Clipboard", command=self.copy_pass).pack(fill="x")

    def update_gen_label(self, val):
        self.len_val_label.config(text=str(int(float(val))))

    def generate_pass(self):
        chars = ""
        if self.use_upper.get(): chars += string.ascii_uppercase
        if self.use_lower.get(): chars += string.ascii_lowercase
        if self.use_digits.get(): chars += string.digits
        if self.use_special.get(): chars += "!@#$%^&*()_+"
        if not chars:
            messagebox.showwarning("Error", "Select at least one character type!")
            return
        pwd = "".join(random.choice(chars) for _ in range(self.len_var.get()))
        self.gen_entry.delete(0, tk.END)
        self.gen_entry.insert(0, pwd)

    def copy_pass(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.gen_entry.get())
        messagebox.showinfo("Copied", "Password copied to clipboard!")

    # ================= TAB 3: ENCODER =================
    def setup_encoder_tab(self):
        container = ttk.Frame(self.tab3)
        container.pack(fill="both", expand=True, padx=20, pady=20)

        col1 = ttk.LabelFrame(container, text=" 1. Source Image ", padding=10)
        col1.pack(side="left", fill="both", expand=True, padx=(0, 10))
        ttk.Button(col1, text="📂 Open Image", command=self.load_image_encoder).pack(pady=5)
        self.lbl_enc_path = tk.Label(col1, text="No File Selected", bg=FRAME_BG, fg="gray", wraplength=200)
        self.lbl_enc_path.pack()
        self.canvas_enc = tk.Canvas(col1, width=250, height=250, bg="#222", highlightthickness=0)
        self.canvas_enc.pack(pady=10)

        col2 = ttk.LabelFrame(container, text=" 2. Secret Data ", padding=10)
        col2.pack(side="right", fill="both", expand=True, padx=(10, 0))
        ttk.Label(col2, text="Secret Message:").pack(anchor="w")
        self.txt_secret = tk.Text(col2, height=5, width=30, bg="#222", fg="white", font=("Arial", 11))
        self.txt_secret.pack(fill="x", pady=5)
        ttk.Label(col2, text="Encryption Password (Optional):").pack(anchor="w", pady=(10,0))
        self.enc_pass = ttk.Entry(col2, show="•", font=("Arial", 11))
        self.enc_pass.pack(fill="x", pady=5)
        ttk.Button(col2, text="🔒 HIDE & SAVE", command=self.hide_data).pack(fill="x", pady=20)

    def load_image_encoder(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])
        if path:
            self.enc_img_source = path
            self.lbl_enc_path.config(text=path.split("/")[-1]) 
            self.display_image(path, self.canvas_enc, 250)

    def display_image(self, path, canvas, size):
        img = Image.open(path)
        img.thumbnail((size, size)) # Fit image within constraints
        
        # Center image logic
        self.tk_img_ref = ImageTk.PhotoImage(img) # Prevent GC
        canvas_width = canvas.winfo_reqwidth()
        canvas_height = canvas.winfo_reqheight()
        
        # Clear previous image
        canvas.delete("all")
        # Center in the defined canvas size
        canvas.create_image(size//2, size//2, image=self.tk_img_ref)
        canvas.image = self.tk_img_ref

    def hide_data(self):
        if not hasattr(self, 'enc_img_source'):
            messagebox.showerror("Error", "Please select an image first.")
            return
        message = self.txt_secret.get("1.0", tk.END).strip()
        if not message:
            messagebox.showerror("Error", "Message cannot be empty.")
            return
        pwd = self.enc_pass.get()
        full_data = f"PASS:{pwd}::MSG:{message}" if pwd else f"NOPASS::MSG:{message}"
        binary_data = ''.join(format(ord(i), '08b') for i in full_data) + '1111111111111110'
        
        try:
            img = Image.open(self.enc_img_source)
            if img.mode != 'RGB': img = img.convert('RGB')
            encoded_img = img.copy()
            pixels = encoded_img.load()
            idx = 0
            limit = len(binary_data)
            width, height = encoded_img.size
            if limit > width * height * 3:
                 messagebox.showerror("Error", "Image is too small for this message!")
                 return

            for y in range(height):
                for x in range(width):
                    r, g, b = pixels[x, y]
                    if idx < limit: r = int(bin(r)[2:-1] + binary_data[idx], 2); idx += 1
                    if idx < limit: g = int(bin(g)[2:-1] + binary_data[idx], 2); idx += 1
                    if idx < limit: b = int(bin(b)[2:-1] + binary_data[idx], 2); idx += 1
                    pixels[x,y] = (r, g, b)
                    if idx >= limit: break
                if idx >= limit: break
                
            save_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png")])
            if save_path:
                encoded_img.save(save_path)
                messagebox.showinfo("Success", "Steganography Complete!\nImage saved.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

    # ================= TAB 4: DECODER (Modified) =================
    def setup_decoder_tab(self):
        container = ttk.Frame(self.tab4)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        
        top_frame = ttk.LabelFrame(container, text=" Source ", padding=10)
        top_frame.pack(fill="x", pady=10)
        ttk.Button(top_frame, text="📂 Select Encrypted Image", command=self.load_image_decoder).pack(side="left")
        
        # حالة التحميل
        self.lbl_dec_status = tk.Label(top_frame, text="No Image", bg=FRAME_BG, fg="gray", padx=10, font=("Segoe UI", 10, "bold"))
        self.lbl_dec_status.pack(side="left")

        # تم تكبير ال Canvas ليكون العرض fit
        self.canvas_dec = tk.Canvas(container, width=250, height=250, bg="#222", highlightthickness=0)
        self.canvas_dec.pack(pady=5)

        pass_frame = ttk.LabelFrame(container, text=" Decryption ", padding=10)
        pass_frame.pack(fill="x", pady=10)
        ttk.Label(pass_frame, text="Enter Password (if needed):").pack(anchor="w")
        self.dec_pass = ttk.Entry(pass_frame, show="•", font=("Arial", 11))
        self.dec_pass.pack(fill="x", pady=5)
        ttk.Button(pass_frame, text="🔓 REVEAL DATA", command=self.reveal_data).pack(fill="x", pady=10)
        
        res_frame = ttk.LabelFrame(container, text=" Hidden Message ", padding=10)
        res_frame.pack(fill="both", expand=True)
        self.txt_output = tk.Text(res_frame, height=5, bg="#222", fg=ACCENT_COLOR, font=("Consolas", 12))
        self.txt_output.pack(fill="both", expand=True)

    def load_image_decoder(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png")])
        if path:
            self.dec_img_source = path
            self.lbl_dec_status.config(text="Image Loaded", fg="white")
            self.display_image(path, self.canvas_dec, 250)

    def reveal_data(self):
        if not hasattr(self, 'dec_img_source'):
            messagebox.showerror("Error", "Load an image first.")
            return

        # --- تفعيل مؤشر التحميل ---
        self.root.config(cursor="watch") # تغيير الماوس
        self.lbl_dec_status.config(text="⏳ Extracting Data... Please Wait", fg=ACCENT_COLOR)
        self.root.update_idletasks() # إجبار الواجهة على التحديث
        
        try:
            img = Image.open(self.dec_img_source)
            binary_data = ""
            pixels = list(img.getdata())
            for pixel in pixels:
                for n in range(3):
                    binary_data += bin(pixel[n])[-1]
            
            delimiter = '1111111111111110'
            if delimiter in binary_data:
                binary_data = binary_data.split(delimiter)[0]
            else:
                self.reset_cursor()
                messagebox.showwarning("Failed", "No valid hidden data found.")
                return
            
            all_bytes = [binary_data[i: i+8] for i in range(0, len(binary_data), 8)]
            decoded_str = ""
            for byte in all_bytes:
                decoded_str += chr(int(byte, 2))

            # --- إصلاح منطق الباسوورد ---
            # البحث عن NOPASS أولاً لتجنب طلب باسوورد غير موجود
            if "NOPASS::MSG:" in decoded_str:
                self.show_msg(decoded_str.split("::MSG:", 1)[1])
            elif "PASS:" in decoded_str:
                parts = decoded_str.split("::MSG:", 1)
                saved_pass = parts[0].replace("PASS:", "")
                actual_msg = parts[1]
                if self.dec_pass.get() == saved_pass:
                    self.show_msg(actual_msg)
                else:
                    self.reset_cursor()
                    messagebox.showerror("Access Denied", "Incorrect Password!")
            else:
                self.show_msg(decoded_str)

        except Exception as e:
            self.reset_cursor()
            messagebox.showerror("Error", f"Decoding failed: {e}")
        
        self.reset_cursor()

    def reset_cursor(self):
        self.root.config(cursor="")
        self.lbl_dec_status.config(text="Ready", fg="white")

    def show_msg(self, msg):
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert("1.0", msg)

if __name__ == "__main__":
    root = tk.Tk()
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass
    app = CyberSecuritySuite(root)
    root.mainloop()