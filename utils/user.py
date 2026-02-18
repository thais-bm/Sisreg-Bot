import json
import os

ARQUIVO = "usuarios.json"

class Paciente:
    def __init__(self, nome_completo, postos=None):
        self.nome_completo = nome_completo
        self.postos = postos if postos else []


def salvar_no_arquivo(id_dc: str, paciente: Paciente):
    """ Recebe um dicionario no padrão:
        ID: id permanente de usuario do discord
        Objeto paciente com os seguintes atributos
            -> Nome: Nome a ser usado na pesquisa
            -> Postos: Postos pra coisinha
        """

    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            try:
                banco_de_dados = json.load(f)
            except:
                banco_de_dados = {}
    else:
        banco_de_dados = {}


    if id_dc not in banco_de_dados:
        banco_de_dados[id_dc] = []
    
    novo_paciente_data = {
        "nome": paciente.nome_completo,
        "postos": paciente.postos
    }

    nomes_ja_salvos = [p["nome"] for p in banco_de_dados[id_dc]]
    if novo_paciente_data["nome"] not in nomes_ja_salvos:
        banco_de_dados[id_dc].append(novo_paciente_data)
    else:
        for p in banco_de_dados[id_dc]:
            if p["nome"] == novo_paciente_data["nome"]:
                p["postos"] = list(set(p["postos"] + paciente.postos)) # Atualiza os postos se o nome tiver cadastrado
    
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(banco_de_dados, f, indent=4, ensure_ascii=False)

def carregar_db():
    """
    Carrega os dados do json
    """
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            try:
                banco_de_dados = json.load(f)
            except Exception: 
                banco_de_dados = {}
    else:
        banco_de_dados = {}

    return banco_de_dados
    




