import tkinter as tk

try:
    import requests
except ModuleNotFoundError:
    raise SystemExit(
        "Instale a biblioteca requests:\n\n"
        "pip install requests"
    )

BG = "#000000"
FG = "#7500AC"
FONT = ("Consolas", 12)

janela = tk.Tk()
janela.title("Consulta Cep Painel")
janela.geometry("500x500")
janela.configure(bg=BG)

console = tk.Text(
    janela,
    bg=BG,
    fg=FG,
    insertbackground=FG,
    font=FONT,
    wrap="word",
    borderwidth=0,
    padx=10,
    pady=10
)
console.pack(fill="both", expand=True)

inicio_comando = "1.0"


def escrever(texto=""):
    console.insert("end", texto + "\n")
    console.see("end")


def buscar_cep(cep):
    cep = cep.strip().replace("-", "")

    if not cep.isdigit() or len(cep) != 8:
        return None

    try:
        resposta = requests.get(
            f"https://viacep.com.br/ws/{cep}/json/",
            timeout=5
        )

        dados = resposta.json()

        if "erro" in dados:
            return None

        return dados

    except:
        return None


def novo_prompt():
    global inicio_comando

    console.insert("end", "> ")
    console.see("end")

    inicio_comando = console.index("insert")
    console.mark_set("insert", "end")
    console.focus_set()


def bloquear(event):
    if console.compare("insert", "<", inicio_comando):
        console.mark_set("insert", "end")

    if event.keysym == "BackSpace":
        if console.compare("insert", "<=", inicio_comando):
            return "break"

    if event.keysym in ("Left", "Up", "Home", "Prior"):
        if console.compare("insert", "<=", inicio_comando):
            return "break"


def enter(event):
    global inicio_comando

    comando = console.get(inicio_comando, "end-1c").strip()

    console.insert("end", "\n")

    if comando.lower() in ("sair", "exit"):
        janela.destroy()
        return "break"

    console.insert("end", "Buscando...\n")
    janela.update()

    dados = buscar_cep(comando)

    if dados:
        console.insert("end", f"CEP: {dados.get('cep','-')}\n")
        console.insert("end", f"Rua: {dados.get('logradouro','-')}\n")
        console.insert("end", f"Bairro: {dados.get('bairro','-')}\n")
        console.insert("end", f"Cidade: {dados.get('localidade','-')}\n")
        console.insert("end", f"Estado: {dados.get('uf','-')}\n")
    else:
        console.insert("end", "CEP inválido ou não encontrado.\n")

    console.insert("end", "\n")

    novo_prompt()

    return "break"


escrever("Painel de Consulta de CEP (API ViaCEP)")
escrever("Digite um CEP (ex: 01310930)")
escrever("Digite 'sair' para fechar.")
escrever()

novo_prompt()

console.bind("<Return>", enter)
console.bind("<KeyPress>", bloquear)

janela.mainloop()
