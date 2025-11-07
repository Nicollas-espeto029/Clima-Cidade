import requests
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

API_KEY = "f9a6b8b752aae392e21765eaefd681aa"
URL_BASE = "https://api.openweathermap.org/data/2.5/weather"

def obter_clima(event=None):
    cidade = entrada_cidade.get()
    if not cidade:
        messagebox.showwarning("Aviso", "Por favor, digite o nome de uma cidade.")
        return

    parametros = {
        "q": cidade,
        "appid": API_KEY,
        "units": "metric",
        "lang": "pt"
    }

    try:
        resposta = requests.get(URL_BASE, params=parametros, timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()

        temperatura = dados["main"]["temp"]
        sensacao = dados["main"]["feels_like"]
        umidade = dados["main"]["humidity"]
        vento = dados["wind"]["speed"]
        descricao = dados["weather"][0]["description"]
        icone_clima = dados["weather"][0]["icon"]

        # Atualiza texto
        resultado.set(
            f"{descricao.capitalize()}\n\n"
            f"🌡️ {temperatura}°C (Sensação: {sensacao}°C)\n"
            f"💧 Umidade: {umidade}%\n"
            f"💨 Vento: {vento} m/s"
        )

        # Baixa e mostra o ícone do clima
        icone_url = f"http://openweathermap.org/img/wn/{icone_clima}@2x.png"
        imagem = Image.open(requests.get(icone_url, stream=True).raw)
        imagem = imagem.resize((100, 100))
        icone_tk = ImageTk.PhotoImage(imagem)
        label_icone.config(image=icone_tk)
        label_icone.image = icone_tk

    except requests.exceptions.HTTPError:
        resultado.set("❌ Cidade não encontrada.")
    except requests.exceptions.RequestException as e:
        resultado.set(f"Erro de conexão: {e}")

# --- Interface Tkinter ---
janela = tk.Tk()
janela.title("🌤️ Consulta de Clima")
janela.geometry("400x450")

# Fundo
try:
    fundo_img = Image.open("foto.jpg")  # imagem local
    fundo_img = fundo_img.resize((400, 450))
    fundo_tk = ImageTk.PhotoImage(fundo_img)
    fundo_label = tk.Label(janela, image=fundo_tk)
    fundo_label.place(x=0, y=0, relwidth=1, relheight=1)
except FileNotFoundError:
    janela.configure(bg="#e3f2fd")  # cor de fundo padrão se a imagem não existir

# Caixa e botões
frame = tk.Frame(janela, bg="#ffffff", bd=0, highlightthickness=0)
frame.pack(pady=20)

tk.Label(frame, text="Digite o nome da cidade:", bg="#ffffff", font=("Arial", 12, "bold")).pack(pady=5)
entrada_cidade = tk.Entry(frame, font=("Arial", 12), justify="center")
entrada_cidade.pack(pady=5)

tk.Button(frame, text="Consultar", command=obter_clima, bg="#64b5f6", fg="white", font=("Arial", 11, "bold"), width=12).pack(pady=10)
entrada_cidade.bind("<Return>", obter_clima)

label_icone = tk.Label(janela, bg="#ffffff")
label_icone.pack(pady=5)

resultado = tk.StringVar()
tk.Label(janela, textvariable=resultado, bg="#ffffff", font=("Arial", 12), justify="center").pack(pady=10)

janela.mainloop()
