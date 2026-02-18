from playwright.async_api import async_playwright
from dotenv import load_dotenv
import os

ARQUIVO_POSTOS = "unidades_saude.txt"

async def gerar_lista_unidades():
    load_dotenv()
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        contexto = await browser.new_context()
        page = await contexto.new_page()

        try:
            await page.goto(os.getenv("SITE"), timeout=60000)

            await page.locator(".p-select-dropdown").click()
            await page.wait_for_selector("li.p-select-option", timeout=10000)
            elementos = await page.locator("li.p-select-option").all()
            
            unidades = []
            for el in elementos:
                nome = await el.get_attribute("aria-label")
                if nome:
                    unidades.append(nome.strip())

            if unidades:
                with open(ARQUIVO_POSTOS, "w", encoding="utf-8") as f:
                    for nome in unidades:
                        f.write(f"{nome}\n")

        except Exception as e:
            print(f"erro: {e}")
        finally:
            await contexto.close()
            await browser.close()


def filtrar_unidades(termo_usuario, caminho_arquivo=ARQUIVO_POSTOS):
    """Pega o termo do usuario e da uma ou mais opções semelhantes"""
    termo_usuario = termo_usuario.lower() 
    
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        unidades = [linha.strip() for linha in f.readlines()]
    
    resultados = [u for u in unidades if termo_usuario in u.lower()]
    
    if resultados:
        return resultados[0]
    return None

 
def verificar_base_de_dados():
    import asyncio
    if not os.path.exists(ARQUIVO_POSTOS):
        asyncio.run(gerar_lista_unidades())