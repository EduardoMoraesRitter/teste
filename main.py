"""
Projeto simples de Reels Docker
Abre o navegador, navega para uma URL e tira um screenshot
"""
import asyncio
import os
from playwright.async_api import async_playwright
from rich import print


async def main():
    """Função principal - abre navegador, navega e tira screenshot"""
    print("[bold blue]🚀 Iniciando Reels Docker - Hello World[/bold blue]")
    
    # URL para visitar (pode ser alterada via variável de ambiente)
    url = os.getenv("TARGET_URL", "https://www.instagram.com")
    
    print(f"[cyan]📸 Navegando para: {url}[/cyan]")
    
    # Inicia o Playwright
    playwright = await async_playwright().start()
    
    try:
        # Abre o navegador (headless=False para ver o navegador)
        headless = os.getenv("HEADLESS", "false").lower() == "true"
        print(f"[cyan]🌐 Abrindo navegador (headless={headless})...[/cyan]")
        
        # Abre o navegador
        browser = await playwright.chromium.launch(
            headless=headless,
            args=["--no-sandbox", "--disable-setuid-sandbox"] if headless else []
        )
        page = await browser.new_page()
        
        # Navega para a URL
        print(f"[yellow]⏳ Carregando página...[/yellow]")
        await page.goto(url, wait_until="load", timeout=30000)
        
        # Aguarda um pouco para garantir que tudo carregou
        await asyncio.sleep(2)
        
        # Tira o screenshot
        os.makedirs("outputs", exist_ok=True)
        screenshot_path = "outputs/screenshot.png"
        print(f"[green]📷 Tirando screenshot...[/green]")
        await page.screenshot(path=screenshot_path, full_page=True)
        
        print(f"[bold green]✅ Screenshot salvo em: {screenshot_path}[/bold green]")
        print("[bold green]🎉 Processo concluído com sucesso![/bold green]")
        
    except Exception as e:
        print(f"[bold red]❌ Erro: {e}[/bold red]")
        raise
    finally:
        # Fecha o navegador
        try:
            await browser.close()
            await playwright.stop()
            print("[cyan]🔒 Navegador fechado[/cyan]")
        except:
            pass


if __name__ == "__main__":
    asyncio.run(main())

