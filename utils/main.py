from playwright.async_api import async_playwright
from dotenv import load_dotenv
import os
from datetime import datetime
import re

async def scraping_sisreg(nome, posto):
    """Script responsavel por controlar o site do sisreg"""
    load_dotenv()

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        contexto = await browser.new_context()
        page = await contexto.new_page()

        # Acessa o site
        await page.goto(os.getenv("SITE"))

        # O que mexe no site e espera carregar
        await page.get_by_role("textbox", name="Nome Completo").click()
        await page.get_by_role("textbox", name="Nome Completo").fill(nome)
        await page.get_by_role("combobox", name="Selecione a Unidade de Saúde").click()
        await page.get_by_role("searchbox").click()
        await page.get_by_role("searchbox").fill(posto)
        await page.get_by_role("option", name=posto.upper()).click()
        submit = page.get_by_role("button", name="Consultar")
        await submit.click()
        await page.wait_for_load_state("networkidle")
        
        # Localiza os <li> que a classe é .border-2 e tem: Seu exame esta...
        textos = await page.locator("li.border-2", has_text="Seu exame esta marcado para").all_inner_texts()

        await contexto.close()
        await browser.close()

        # Retorna com o filtro de periodo
        return filtrar_exames_por_periodo(textos)
    

def filtrar_exames_por_periodo(lista_textos, mes=1, ano=2026):
    """Data de corte para reduzir o tamanho dos elementos que chegam.
    Tipo assim: a partir do mes X e ano Y apenas. 
    A data no sisreg tem o padrão: DD.MM.YY.
    Usando expressões regulares aqui.
    """
    exames_filtrados = []
    data_corte = datetime(ano, mes, 1)

    for texto in lista_textos:
        match = re.search(r'(\d{2}\.\d{2}\.\d{2,4})', texto)
        if match:
            data_str = match.group(1)
            try:
                data_exame = datetime.strptime(data_str, "%d.%m.%y")
                if data_exame >= data_corte:
                    exames_filtrados.append(texto)
            except ValueError:
                continue
                
    return exames_filtrados