"""Une plantilla.html con tablero_datos.json y crea index.html, el tablero que se abre en el navegador."""
from pathlib import Path

datos = Path("tablero_datos.json").read_text(encoding="utf-8").replace("</", "<\\/")
pagina = Path("plantilla.html").read_text(encoding="utf-8").replace("/*DATOS*/", datos)
Path("index.html").write_text(pagina, encoding="utf-8")
print("index.html listo")
