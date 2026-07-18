import customtkinter as ctk
from config import APP_NAME, VERSION

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title(f"{APP_NAME} {VERSION}")
app.geometry("1000x650")
app.resizable(False, False)

label = ctk.CTkLabel(
    app,
    text="🔐 SecureCrypt\nAdvanced File Encryption Manager",
    font=("Segoe UI", 24, "bold")
)

label.pack(expand=True)

app.mainloop()
