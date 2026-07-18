import customtkinter as ctk
from tkinter import filedialog

from core.encrypt import encrypt_file
from core.decrypt import decrypt_file


class Dashboard(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("SecureCrypt")

        self.geometry("900x600")

        self.resizable(False, False)

        self.selected_file = ""

        self.build_ui()

    def build_ui(self):

        title = ctk.CTkLabel(
            self,
            text="🔐 SecureCrypt",
            font=("Segoe UI", 30, "bold"),
        )

        title.pack(pady=20)

        subtitle = ctk.CTkLabel(
            self,
            text="Advanced File Encryption Manager",
            font=("Segoe UI", 16),
        )

        subtitle.pack()

        self.file_label = ctk.CTkLabel(
            self,
            text="No File Selected",
            width=500,
        )

        self.file_label.pack(pady=20)

        browse = ctk.CTkButton(
            self,
            text="Browse File",
            command=self.choose_file,
        )

        browse.pack()

        self.password = ctk.CTkEntry(
            self,
            width=300,
            show="*",
            placeholder_text="Enter Password",
        )

        self.password.pack(pady=20)

        encrypt = ctk.CTkButton(
            self,
            text="Encrypt",
            command=self.encrypt,
        )

        encrypt.pack(pady=10)

        decrypt = ctk.CTkButton(
            self,
            text="Decrypt",
            command=self.decrypt,
        )

        decrypt.pack()

        self.status = ctk.CTkLabel(
            self,
            text="Ready",
        )

        self.status.pack(pady=25)

    def choose_file(self):

        file = filedialog.askopenfilename()

        if file:

            self.selected_file = file

            self.file_label.configure(text=file)

    def encrypt(self):

        if not self.selected_file:

            self.status.configure(text="Select File First")

            return

        try:

            encrypt_file(
                self.selected_file,
                self.password.get(),
            )

            self.status.configure(
                text="Encryption Successful"
            )

        except Exception as e:

            self.status.configure(text=str(e))

    def decrypt(self):

        if not self.selected_file:

            self.status.configure(text="Select File First")

            return

        try:

            decrypt_file(
                self.selected_file,
                self.password.get(),
            )

            self.status.configure(
                text="Decryption Successful"
            )

        except Exception as e:

            self.status.configure(text=str(e))
