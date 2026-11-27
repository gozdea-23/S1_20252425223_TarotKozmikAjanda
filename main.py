import customtkinter as ctk


def main():
    ctk.set_appearance_mode("dark")
    pencere = ctk.CTk()
    pencere.title("Tarot Günlüğü & Kozmik Ajanda")
    pencere.geometry("900x600")
    pencere.configure(fg_color="#0F1021")

    baslik = ctk.CTkLabel(
        pencere,
        text="Tarot Günlüğü & Kozmik Ajanda",
        text_color="#D4AF37",
        font=("Helvetica", 22, "bold")
    )
    baslik.pack(pady=40)

    pencere.mainloop()


if __name__ == "__main__":
    main()


#duzenlenecek