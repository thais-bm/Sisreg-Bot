# 🏥 Sisreg Consulta Bot

Um bot para Discord que facilita a consulta de exames no portal **Sisreg Manaus**. Em vez de preencher manualmente o formulário para cada familiar ou unidade de saúde, o bot automatiza esse processo e centraliza as respostas no seu canal.

## Status do Projeto

Este projeto foi desenvolvido em poucas horas para uso pessoal e familiar, portanto, **pode conter bugs** e decisões de design de software altamente questionáveis.

* **Busca Flexível:** A busca por unidades pode ser ambígua (ex: "Luiz" pode retornar "USF LUIZ MONTENEGRO" ou "USF DR LUIZ MONTENEGRO"). Verifique sempre as unidades confirmadas no cadastro.
* **Validação de Dados:** Não há validação rigorosa de nomes completos ou tratamento exaustivo de exceções de rede.
* **Contribuições:** Sugestões e melhorias via *Pull Request* são muito bem-vindas! 

## O que este projeto faz?

* **Multi-Paciente:** Um único usuário do Discord pode gerenciar exames de várias pessoas de forma independente.
* **Busca Inteligente de Unidades:** Permite digitar apenas parte do nome da unidade de saúde.
* **Filtro de Período:** Ignora automaticamente registros antigos, focando em agendamentos a partir de **janeiro de 2026** (configurável em `utils/main.py`).
* **Autossuficiência:** Gera automaticamente a base de dados de unidades (`unidades_saude.txt`) no primeiro uso através de scraping.

## Ideias para o futuro
* Sistema de Notificação automática: Você só recebe mensagem se tiver alguma novidade.
* Comandos de `!remover` e `!listar` para gerenciar os usuários cadastrados
* Para resolver o problema da ambiguidade (ex: Luiz vs Dr. Luiz)

## O que está sendo usado? (Tecnologias e bibliotecas)

* **Python 3.13+** gerenciado via **uv**
* **discord.py**: Interface do bot
* **Playwright**: Automação do navegador para extração de dados

## 🚀 Instalação e Execução

### 1. Requisitos

* [uv](https://github.com/astral-sh/uv) instalado.
* Token de Bot do Discord e o ID do canal onde o bot enviará mensagens.

### 2. Configuração

Configure o arquivo `.env` (use o `.env.exemple` como base):

```env
TOKEN=seu_token_aqui
CHANNEL_ID=id_do_canal_de_texto
SITE=https://consultasisreg.manaus.am.gov.br/
```

### 3. Instalação e Início

```bash
# Sincronizar dependências e criar ambiente virtual
uv sync

# Instalar navegadores do Playwright
uv run playwright install chromium

# Iniciar o bot
uv run bot.py

```

## ⌨️ Comandos Disponíveis

* `!cadastrar`: Inicia o fluxo interativo para registrar paciente e unidades.
* `!consulta`: Realiza a varredura em tempo real no Sisreg para todos os cadastros vinculados ao seu ID.

## 📁 Estrutura do Código

```text
├── bot.py                # Comandos e eventos do Discord
├── pyproject.toml        # Dependências e config Python
├── utils/
│   ├── main.py           # Motor de Scraping e Filtro de Datas
│   ├── unidades.py       # Gestão da lista de postos de saúde
│   └── user.py           # Gestão da base de dados usuarios.json
├── usuarios.json         # Dados dos pacientes cadastrados
└── unidades_saude.txt    # Lista oficial de unidades (gerada na primeira vez que rodar o bot)
```