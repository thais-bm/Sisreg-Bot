from playwright.async_api import Page, TimeoutError
import os

from utils.logger import setup_logger

logger = setup_logger("SisregPage")


class SisregPage:
    def __init__(self, page: Page):
        self.page = page

        # Seletores do site do sisreg
        self.input_nome = page.get_by_role("textbox", name="Nome Completo")
        self.combo_posto = page.get_by_role("combobox", name="Selecione a Unidade de Saúde")
        self.search_posto = page.get_by_role("searchbox")
        self.btn_consultar = page.get_by_role("button", name="Consultar")
        self.lista_resultados = page.locator("li.border-2", has_text="Seu exame esta marcado para")

    async def navegar(self):
        logger.info("Tentando acessar o site do Sisreg...")
        try:
            await self.page.goto(os.getenv("SITE"), timeout=30000, wait_until="domcontentloaded")
            logger.debug("Página carregada com sucesso.")
        except Exception as e:
            logger.error(f"Falha ao carregar site: {e}")
            raise RuntimeError(f"Erro inesperado ao acessar o Sisreg: {str(e)}")

    async def preencher_busca(self, nome: str, posto: str):
        logger.info(f"Preenchendo busca para: {nome} no posto: {posto}")
        await self.input_nome.fill(nome)
        await self.combo_posto.click()

        await self.search_posto.click()
        await self.search_posto.fill(posto)

        await self.page.get_by_role("option", name=posto.upper()).click()
        logger.debug("Campos de busca preenchidos.")

    async def confirmar_consulta(self):
        await self.btn_consultar.click()
        await self.page.wait_for_load_state("domcontentloaded")

    async def extrair_resultados(self) -> list:
        return await self.lista_resultados.all_inner_texts()

        
