import tkinter as tk
from tkinter import messagebox

def confirmar_agendamento():
    cliente = entry_nome.get()
    servico = entry_servico.get()
    if cliente and servico:
        messagebox.showinfo("Sucesso", f"Agendamento feito para {cliente}\nServiço: {servico}")
    else:
        messagebox.showwarning("Erro", "Por favor, preencha todos os campos!")

# Criando a janela principal
janela = tk.Tk()
janela.title("Sistema Barbearia v1.0")
janela.geometry("300x250")

# Elementos da Tela
tk.Label(janela, text="NOME DO CLIENTE:").pack(pady=5)
entry_nome = tk.Entry(janela)
entry_nome.pack(pady=5)

tk.Label(janela, text="SERVIÇO (Corte/Barba):").pack(pady=5)
entry_servico = tk.Entry(janela)
entry_servico.pack(pady=5)

btn = tk.Button(janela, text="Agendar Horário", command=confirmar_agendamento, bg="green", fg="white")
btn.pack(pady=20)

janela.mainloop()
