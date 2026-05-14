import tkinter as tk
from tkinter import ttk

def enviar_dados():
    nome = entry_nome.get()
    cargo = combo_cargo.get()
    resultado.config(text=f"Usuário: {nome} | Cargo: {cargo}")

# Janela principal
root = tk.Tk()
root.title("Formulário Profissional")
root.geometry("325x250")

# Estilização
style = ttk.Style()
style.theme_use('clam') # Tenta usar um tema mais moderno ('clam', 'alt', 'default', 'vista')

# Frame principal para organizar o conteúdo
frame = ttk.Frame(root, padding="20")
frame.pack(fill=tk.BOTH, expand=True)

# Layout usando Grid
ttk.Label(frame, text="Nome Completo:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
entry_nome = ttk.Entry(frame, width=30)
entry_nome.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame, text="Cargo:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
# ComboBox é uma exclusividade do ttk
combo_cargo = ttk.Combobox(frame, values=["Desenvolvedor", "Designer", "Gerente", "Analista"], width=27)
combo_cargo.grid(row=1, column=1, padx=5, pady=5)
combo_cargo.current(0) # Seleciona o primeiro item por padrão

# Botão
btn = ttk.Button(frame, text="Enviar Cadastro", command=enviar_dados)
btn.grid(row=2, column=0, columnspan=2, pady=20)

# Label de resultado
resultado = ttk.Label(frame, text="", font=("Arial", 10, "bold"))
resultado.grid(row=3, column=0, columnspan=2)

root.mainloop()
