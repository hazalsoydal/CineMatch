import tkinter as tk
from PIL import Image, ImageTk
from main import calculate_total_match_score, get_match_comment  # Fonksiyonları main.py'den alıyoruz

class Cinematch:

    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("500x600")
        self.root.title("CineMatch")
        self.root.configure(bg="silver")

        # Logo yükleme ve boyutlandırma
        image = Image.open("logo.png")
        target_width = 250
        aspect_ratio = image.height / image.width
        target_height = int(target_width * aspect_ratio)
        resized_image = image.resize((target_width, target_height), Image.Resampling.LANCZOS)
        heading_img = ImageTk.PhotoImage(resized_image)

        # Logo etiketi
        self.heading_label = tk.Label(self.root, image=heading_img, bg="silver")
        self.heading_label.image = heading_img  # referansı kaybetmemek için
        self.heading_label.pack(pady=20)

        # user1
        self.user1_label = tk.Label(self.root, text="Your name:", bg="silver")
        self.user1_label.pack()
        self.user1_entry = tk.Entry(self.root)
        self.user1_entry.pack(pady=5)

        # user2
        self.user2_label = tk.Label(self.root, text="Your soulmate's name:", bg="silver")
        self.user2_label.pack()
        self.user2_entry = tk.Entry(self.root)
        self.user2_entry.pack(pady=5)

        # Buton (cursor güncellendi)
        self.match_button = tk.Button(
            self.root,
            text="Calculate Love",
            command=self.run_match,
            cursor="hand2"  # ← Fare üzerine gelince el şekli
        )
        self.match_button.pack(pady=20)

        # Sonuç etiketi
        self.result_label = tk.Label(
            self.root,
            text="",
            bg="silver",
            font=("Arial", 12),
            wraplength=450,
            justify="center"
        )
        self.result_label.pack(pady=20)

        self.root.mainloop()

    def run_match(self):
        user1 = self.user1_entry.get()
        user2 = self.user2_entry.get()

        if not user1 or not user2:
            self.result_label.config(text="Please enter both usernames.")
            return

        score, percent = calculate_total_match_score(user1, user2)
        comment = get_match_comment(percent)

        output = f"💖 Match Score: {score}/100\n📊 Match Percentage: %{percent:.2f}\n\n{comment}"
        self.result_label.config(text=output)


if __name__ == "__main__":
    Cinematch()
