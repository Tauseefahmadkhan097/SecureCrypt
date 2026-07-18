import customtkinter as ctk


def create_title(master, text: str):
    """
    Create a standard title label.
    """

    return ctk.CTkLabel(
        master,
        text=text,
        font=("Segoe UI", 28, "bold"),
    )


def create_subtitle(master, text: str):
    """
    Create a standard subtitle label.
    """

    return ctk.CTkLabel(
        master,
        text=text,
        font=("Segoe UI", 15),
    )
