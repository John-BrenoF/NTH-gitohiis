from notohiis_core import ActivityLog
from tkinter import messagebox


def avisar(mensagem, parent=None):
    messagebox.showwarning("gitohiis", mensagem, parent=parent)


def falha(mensagem, parent=None):
    ActivityLog.record("falhou", "erro", 0.0, f"gitohiis: {mensagem}", "!")
    messagebox.showerror("gitohiis", mensagem, parent=parent)
