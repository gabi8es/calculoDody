import random
import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

def generar_operaciones(n, operador, max_valor):
    """
    Genera una lista de n operaciones matemáticas con el operador y valor máximo indicados.
    """
    operaciones = []
    operador = operador.strip()

    for _ in range(n):
        a = random.randint(1, max_valor)
        b = random.randint(1, max_valor)

        # Evitar divisiones por cero y asegurar divisiones enteras (si se desea)
        if operador == "/":
            b = random.randint(1, max_valor)
            if b == 0:
                b = 1
            a = b * random.randint(1, max_valor // b if max_valor // b > 0 else 1)

        operaciones.append(f"{a} {operador} {b} =")

    return operaciones


def generar_pdf(operaciones, operador, max_valor, nombre_archivo="operaciones.pdf"):
    """
    Genera un PDF con las operaciones dispuestas en 3 columnas.
    """
    doc = SimpleDocTemplate(nombre_archivo, pagesize=A4)
    estilos = getSampleStyleSheet()
    contenido = []

    # Título
    titulo = f"Operaciones de {operador} (operandos ≤ {max_valor})"
    contenido.append(Paragraph(f"<b>{titulo}</b>", estilos["Title"]))
    contenido.append(Spacer(1, 20))

    # Crear lista de filas para la tabla (3 columnas)
    filas = []
    for i in range(0, len(operaciones), 3):
        fila = []
        for j in range(3):
            if i + j < len(operaciones):
                op = operaciones[i + j]
                fila.append(f"{i + j + 1:02d}. {op}")
            else:
                fila.append("")  # Celda vacía si no hay más operaciones
        filas.append(fila)

    # Crear tabla
    tabla = Table(filas, colWidths=[170, 170, 170])
    tabla.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))

    contenido.append(tabla)
    doc.build(contenido)
    print(f"✅ PDF generado: {nombre_archivo}")


if __name__ == "__main__":
    # Permitir parámetros desde la terminal
    if len(sys.argv) < 3:
        print("Uso: python generar_operaciones.py <operador> <max_valor>")
        print("Ejemplo: python generar_operaciones.py + 20")
        sys.exit(1)

    operador = sys.argv[1]
    max_valor = int(sys.argv[2])

    operaciones = generar_operaciones(60, operador, max_valor)
    nombre_pdf = f"operaciones_{operador}_{max_valor}.pdf"
    generar_pdf(operaciones, operador, max_valor, nombre_pdf)