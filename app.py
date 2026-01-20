from deep_translator import GoogleTranslator
import customtkinter as ctk
from tkinter import messagebox

# Configuguração de tema
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Idiomas disponíveis
IDIOMAS = {
    "Português": "pt",
    "Inglês": "en",
    "Espanhol": "es",
    "Francês": "fr",
    "Alemão": "de",
    "Italiano": "it",
    "Russo": "ru",
    "Japonês": "ja"
}

# Função de tradução
def traduzir_texto():
    texto = entrada_texto.get("1.0", "end").strip()
    idioma_origem = IDIOMAS[combo_origem.get()]
    idioma_destino = IDIOMAS[combo_destino.get()]
    
    if not texto:
        messagebox.showwarning("Aviso", "Digite um texto a ser traduzido.")
        return
    try:
        traducao = GoogleTranslator(
            source=idioma_origem,
            target=idioma_destino
        ).translate(texto)
        
        saida_texto.delete("1.0", "end")
        saida_texto.insert("end", traducao)
               
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao traduzir:\n{e}")
        
# Janela principal
app = ctk.CTk()
app.title("Tradutor Powered with Python")
app.geometry("600x590")

# Titulo
titulo = ctk.CTkLabel(app, text="🌍 Tradutor de Idiomas", font=("Arial", 22, "bold"))
titulo.pack(pady=15)

# Frame de idiomas
frame_idiomas = ctk.CTkFrame(app)
frame_idiomas.pack(pady=10)

combo_origem = ctk.CTkComboBox(
    frame_idiomas, 
    values=list(IDIOMAS.keys()), 
    width=200
)
combo_origem.set("Inglês")
combo_origem.grid(row=0, column=0, padx=10, pady=10)

combo_destino = ctk.CTkComboBox(
    frame_idiomas,
    values=list(IDIOMAS.keys()),
    width=200  
)
combo_destino.set("Português") 
combo_destino.grid(row=0, column=1, padx=10, pady=10)

# Texto de entrada
label_texto = ctk.CTkLabel(app, text="Texto original:", font=("Arial", 15))
label_texto.pack(anchor="w", padx=20)

entrada_texto = ctk.CTkTextbox(app, height=150, font=("Arial", 15))
entrada_texto.pack(padx=20, pady=10, fill="x")

# Botão de traduzir
botao_traduzir = ctk.CTkButton(
    app,
    text="Traduzir",
    command=traduzir_texto
)
botao_traduzir.pack(pady=10)

# Texto traduzido
label_saida = ctk.CTkLabel(app, text="Texto traduzido:", font=("Arial", 15))
label_saida.pack(anchor="w", padx=20)

saida_texto = ctk.CTkTextbox(app, height=150, font=("Arial", 15))
saida_texto.pack(padx=20, pady=10, fill="x")

# Executar app
app.mainloop()