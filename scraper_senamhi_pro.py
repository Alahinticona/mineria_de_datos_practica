# -*- coding: utf-8 -*-
"""
🌍 SENAMHI SCRAPER - Descarga CSV con manejo de Cloudflare
Versión práctica para superar verificación "No eres un robot"
"""

import time
import os
import pandas as pd

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress
import questionary

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

console = Console()

CSV_DEPARTAMENTOS = "estaciones_senamhi_amazonas.csv"

console.print(Panel.fit(
    "[bold cyan]🌍 SENAMHI SCRAPER - DESCARGA CSV CON CLOUDFLARE[/bold cyan]\n"
    "[white]Manejo de verificación humana + Exportar a CSV[/white]",
    title="🚀 Iniciando", border_style="blue"
))

carpeta_destino = questionary.path(
    "📁 ¿Dónde quieres guardar los archivos CSV?",
    default="D:\\octavo ciclo\\mineria de datos\\datos de senami\\CSV_Historicos"
).ask()

os.makedirs(carpeta_destino, exist_ok=True)

df_deptos = pd.read_csv(CSV_DEPARTAMENTOS)
opciones = [nombre for nombre in df_deptos['nombre'] if nombre != "Perú"]

seleccionados = questionary.checkbox(
    "Selecciona los departamentos:",
    choices=opciones
).ask()

if not seleccionados:
    console.print("[red]No seleccionaste departamentos.[/red]")
    exit()

console.print("\n[yellow]Importante:[/yellow] Cuando aparezca el desafío de Cloudflare (verificación), resuélvelo manualmente.")
console.print("Luego el programa continuará automáticamente.\n")

def procesar_departamento(nombre_depto, url_depto):
    console.print(f"[bold cyan]🌎 Procesando {nombre_depto}...[/bold cyan]")
    descargados = 0
    
    try:
        options = Options()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        # options.add_argument("--headless=new")   # Descomenta solo después de probar

        prefs = {"download.default_directory": carpeta_destino, "download.prompt_for_download": False}
        options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.get(url_depto)

        # Esperar iframe
        WebDriverWait(driver, 30).until(EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, "iframe")))
        time.sleep(8)

        markers = driver.find_elements(By.CSS_SELECTOR, ".leaflet-marker-icon, img.leaflet-marker-icon")
        console.print(f"   → {len(markers)} marcadores encontrados")

        for i, marker in enumerate(markers[:15]):   # Limitado a 15 por departamento para no tardar demasiado
            try:
                console.print(f"   [{i+1}] Abriendo estación...")
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", marker)
                marker.click()
                time.sleep(4)

                # Cambiar a pestaña Tabla
                try:
                    tabla = WebDriverWait(driver, 10).until(
                        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Tabla')]"))
                    )
                    tabla.click()
                    time.sleep(3)
                except:
                    pass

                # Click en Exportar a CSV
                try:
                    export_btn = WebDriverWait(driver, 12).until(
                        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Exportar a CSV')]"))
                    )
                    export_btn.click()
                    console.print(f"      ✓ CSV descargado")
                    descargados += 1
                    time.sleep(4)
                except:
                    console.print("      → No se encontró botón Exportar a CSV")

                # Cerrar popup
                try:
                    close = driver.find_element(By.CSS_SELECTOR, ".leaflet-popup-close-button")
                    close.click()
                except:
                    pass

            except Exception as inner_e:
                continue

        driver.quit()
        console.print(f"[green]✓ Finalizado {nombre_depto} → {descargados} CSV descargados[/green]")
        return descargados

    except Exception as e:
        console.print(f"[red]✗ Error en {nombre_depto}: {e}[/red]")
        return 0

# ====================== EJECUCIÓN ======================
total = 0
with Progress() as progress:
    task = progress.add_task("[cyan]Procesando departamentos...", total=len(seleccionados))

    for depto in seleccionados:
        url = df_deptos[df_deptos['nombre'] == depto]['enlace'].iloc[0]
        total += procesar_departamento(depto, url)
        progress.advance(task)

console.print("\n[bold green]✅ PROCESO FINALIZADO[/bold green]")
console.print(f"Total CSV descargados: [bold]{total}[/bold]")
console.print(f"\n📁 Archivos guardados en: [bold]{carpeta_destino}[/bold]")