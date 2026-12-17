# 🌍 Tradutor de Idiomas em Python

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-527866?style=for-the-badge)
![deep-translator](https://img.shields.io/badge/deep--translator-527866?style=for-the-badge)

## 📋 Sobre o projeto

O **Tradutor de Idiomas** é uma aplicação desktop para traduzir textos entre oito idiomas em uma única janela.

### Como funciona na prática

1. Digite ou cole o texto, selecione os idiomas de origem e destino e clique em **Traduzir**.
2. O resultado aparece em um campo separado. A janela avisa quando a entrada está vazia ou quando a tradução falha.

### Como o projeto é construído

A interface usa CustomTkinter e a tradução é feita pelo `GoogleTranslator` da biblioteca `deep-translator`, que depende de conexão com a internet.

---

## ✨ Funcionalidades

- Interface gráfica moderna e amigável com **CustomTkinter**  
- Tradução em tempo real utilizando **GoogleTranslator**  
- Suporte a múltiplos idiomas:
  - Português  
  - Inglês  
  - Espanhol  
  - Francês  
  - Alemão  
  - Italiano  
  - Russo  
  - Japonês  
- Tratamento de erros e alertas para o usuário  
- Aplicação empacotada em **.exe** com ícone personalizado 🎨  

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/)  
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)  
- [deep-translator](https://pypi.org/project/deep-translator/)  
- Tkinter (biblioteca padrão do Python para GUI)  

---

## 🗂️ Estrutura do projeto

```text
Tradutor_idiomas/
├── app.py                            # Interface CustomTkinter, seleção de idiomas e lógica de tradução
├── google-translation-sem-preto.ico  # Ícone da aplicação desktop
└── README.md                         # Documentação do projeto
```

## ⚙️ Instalação e uso

Clone o repositório e execute estes comandos no terminal.

```bash
git clone https://github.com/Cleverson10C/Tradutor_idiomas.git
cd Tradutor_idiomas
python -m pip install deep-translator customtkinter
python app.py
```

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
