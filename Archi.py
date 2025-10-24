import pandas as pd
import matplotlib
matplotlib.use('Agg')  
import matplotlib.pyplot as plt
import os

ruta_json = "notas.json"
ruta_html = "resultado.html"
ruta_img = "grafica.png"

if not os.path.exists(ruta_json):
    print("No se encontró el archivo notas.json")
else:
    notas = pd.read_json(ruta_json, typ="series")

    asignaturas = ["Matemáticas", "Lenguaje", "Ciencias", "Historia", "Inglés"]
    valores = [notas[a] for a in asignaturas]

    promedio = sum(valores) / len(asignaturas)
    nombre = notas.get("Nombre", "Estudiante")

    plt.bar(asignaturas, valores, color="skyblue", edgecolor="black")
    plt.title(f"Notas de {nombre}")
    plt.ylabel("Nota")
    plt.ylim(0, 10)
    plt.tight_layout()
    plt.savefig(ruta_img)
    plt.close()

    html = f"""
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Resultado de Notas</title>
    </head>
    <body style="font-family: Arial; margin: 40px;">
        <h2>Resultado de {nombre}</h2>
        <table border="1" cellpadding="6" style="border-collapse: collapse;">
            <tr><th>Asignatura</th><th>Nota</th></tr>
            {''.join(f'<tr><td>{a}</td><td>{notas[a]}</td></tr>' for a in asignaturas)}
        </table>
        <h3>Promedio general: {round(promedio, 2)}</h3>
        <img src="{ruta_img}" alt="Gráfica de notas" width="500">
    </body>
    </html>
    """

    with open(ruta_html, "w", encoding="utf-8") as f:
        f.write(html)

    print("Archivo resultado.html creado correctamente")