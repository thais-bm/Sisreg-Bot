import os
import re
from datetime import datetime
from playwright.async_api import async_playwright

from bot.pages import SisregPage

class SisregBot:
    def __init__(self, data_corte=None):
        self.data_corte = data_corte or datetime.now().date()

    def _filtrar_por_periodo(self, lista_consultas: list) -> list:
        exames_filtrados = []
        for texto in lista_consultas:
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
    
    async def executar(self, nome: str, posto: str):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()

            sisreg = SisregPage(page=page)

            await sisreg.navegar()
            await sisreg.preencher_busca(nome, posto)
            await sisreg.confirmar_consulta()

            resultados_brutos = await sisreg.extrair_resultados()

            await browser.close()

            return self._filtrar_por_periodo(resultados_brutos)




        