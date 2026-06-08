import json
import os
import tkinter as tk
from conta import Conta

# --- INTERFACE GRÁFICA E LÓGICA DE CADASTRO ---


def cadastrar():
    agencia = input_agencia.get().strip()
    titular = input_titular.get().strip()
    cpf = input_cpf.get().strip()

    # Validação simples para não cadastrar campos vazios
    if not agencia or not titular or not cpf:
        label_resposta.config(
            text="Erro: Todos os campos são obrigatórios!", fg="red"
        )
        return

    # 1. Instancia a nova conta usando a classe fornecida
    nova_conta = Conta(titular, agencia, cpf)
    dados_nova_conta = nova_conta.to_dict()

    arquivo_nome = "contas.json"
    contas_existentes = []

    # 2. Tenta ler o arquivo JSON se ele já existir
    if os.path.exists(arquivo_nome):
        try:
            with open(arquivo_nome, "r", encoding="utf-8") as arquivo:
                contas_existentes = json.load(arquivo)
        except json.JSONDecodeError:
            # Se o arquivo estiver corrompido ou vazio, começamos uma lista nova
            contas_existentes = []

    # 3. Adiciona a nova conta na lista de contas
    contas_existentes.append(dados_nova_conta)

    # 4. Salva a lista atualizada de volta no arquivo JSON
    with open(arquivo_nome, "w", encoding="utf-8") as arquivo:
        json.dump(contas_existentes, arquivo, indent=4, ensure_ascii=False)

    # 5. Dá o feedback na tela e limpa os campos de entrada
    label_resposta.config(
        text=f"Conta de {titular} cadastrada com sucesso!", fg="green"
    )

    input_agencia.delete(0, tk.END)
    input_titular.delete(0, tk.END)
    input_cpf.delete(0, tk.END)


app = tk.Tk()
app.title("BANCO DSB - GERENTE")
app.geometry("400x400")

# AGENCIA
label_agencia = tk.Label(app, text="AGÊNCIA:")
label_agencia.pack(pady=5)
input_agencia = tk.Entry(app)
input_agencia.pack()

# TITULAR
label_titular = tk.Label(app, text="TITULAR:")
label_titular.pack(pady=5)
input_titular = tk.Entry(app)
input_titular.pack()

# CPF
label_cpf = tk.Label(app, text="CPF:")
label_cpf.pack(pady=5)
input_cpf = tk.Entry(app)
input_cpf.pack()

# CADASTRAR
botao = tk.Button(app, text="Cadastrar", command=cadastrar)
botao.pack(pady=15)

# RESPOSTA
label_resposta = tk.Label(app, text="", font=("Arial", 10, "bold"))
label_resposta.pack(pady=5)

app.mainloop()
