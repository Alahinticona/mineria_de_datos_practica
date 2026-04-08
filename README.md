✅ MANUAL DE USUARIO COMPLETO
SENAMHI SCRAPER PRO - Versión Final con Selenium
(Lista completa de estaciones + coordenadas)

1. ¿Qué hace este programa?
Este script automatiza la extracción de todas las estaciones hidrometeorológicas de SENAMHI (Perú) de forma profesional:

Extrae el nombre real de cada estación.
Obtiene coordenadas (latitud y longitud) cuando es posible.
Detecta el tipo de estación.
Guarda todo en archivos CSV ordenados por departamento.
Usa Selenium para interactuar con el mapa interactivo de SENAMHI.

Ideal para tu proyecto de Minería de Datos.

2. Requisitos

Python 3.11 o superior (estás usando Python 3.14)
Conexión a internet estable
Google Chrome instalado


3. Instalación de librerías (una sola vez)
Abre PowerShell como administrador y ejecuta este comando:
PowerShell& "C:/Users/INTEL/AppData/Local/Programs/Python/Python314/python.exe" -m pip install requests beautifulsoup4 pandas selenium webdriver-manager rich questionary

4. Estructura de carpetas que se crea
textD:\octavo ciclo\mineria de datos\datos de senami\
├── Amazonas\
│   └── estaciones_Amazonas.csv
├── Loreto\
│   └── estaciones_Loreto.csv
├── Madre_de_Dios\
│   └── estaciones_Madre_de_Dios.csv
├── Ucayali\
│   └── estaciones_Ucayali.csv
└── ... (un carpeta por cada departamento seleccionado)
Cada CSV contiene columnas:

departamento
nombre
tipo
latitud
longitud
altitud
enlace


5. Cómo usar el programa (Paso a paso)

Coloca el archivo scraper_senamhi_pro.py en la carpeta donde tienes tu proyecto.
Asegúrate de tener el archivo estaciones_senamhi_amazonas.csv en la misma carpeta.
Ejecuta el script con:

PowerShell& "C:/Users/INTEL/AppData/Local/Programs/Python/Python314/python.exe" "d:/octavo ciclo/mineria de datos/ejercicios/scraper_senamhi_pro.py"

Sigue las instrucciones en pantalla:
Elige la carpeta donde quieres guardar los resultados.
Selecciona los departamentos que deseas procesar (usa espacio para marcar y Enter para confirmar).
Si aparece Cloudflare ("No eres un robot"), resuélvelo manualmente una sola vez.

El programa hará el resto automáticamente.


6. Consejos importantes

Primera ejecución: Deja comentada la línea --headless=new para ver el navegador y poder resolver Cloudflare fácilmente.
Tiempo estimado: 1–3 minutos por departamento (depende de la cantidad de estaciones).
Cloudflare: Solo aparece la primera vez o cuando Selenium se detecta como bot. Resuélvelo manualmente y el resto continúa solo.
Límite seguro: El script procesa todos los marcadores encontrados. Si quieres ir más rápido, puedes modificar la línea for i, marker in enumerate(markers): por for i, marker in enumerate(markers[:15]): (solo 15 estaciones por departamento).


7. Solución de problemas comunes

ProblemaSoluciónError ModuleNotFoundErrorEjecuta el comando de instalación de librerías otra vezCloudflare aparece constantementeResuélvelo manualmente la primera vez o ejecuta sin --headlessNo se descargan coordenadasEs normal en algunas estaciones (el mapa no siempre las muestra)El navegador se cierra muy rápidoDeja comentada la línea de headlessError con ChromeDriverEjecuta el script de nuevo (se descarga automáticamente)

8. Archivos generados

Un archivo CSV por departamento con la lista de estaciones.
Todos los archivos quedan en carpetas separadas y bien organizadas.
Puedes abrirlos directamente con Excel o usarlos en Python/R para análisis.
