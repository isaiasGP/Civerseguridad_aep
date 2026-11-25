'''
import tkinter as tk


def crear_dibujo():
	ventana = tk.Tk()
	ventana.title("Atardecer chido")
	ventana.resizable(False, False)

	ancho, alto = 900, 600
	lienzo = tk.Canvas(ventana, width=ancho, height=alto, highlightthickness=0)
	lienzo.pack()

	# Cielo degradado hecho con franjas.
	colores = ["#172554", "#293b70", "#6b4c83", "#d16b78", "#f6a66f"]
	for y in range(0, 390, 4):
		indice = min(y // 80, len(colores) - 1)
		lienzo.create_rectangle(0, y, ancho, y + 4, fill=colores[indice], outline="")

	# Sol y destellos.
	lienzo.create_oval(345, 115, 555, 325, fill="#ffd166", outline="#ffe8a3", width=5)
	for x, y, radio in [(145, 90, 3), (240, 165, 2), (685, 92, 3), (760, 215, 2), (610, 62, 2)]:
		lienzo.create_oval(x-radio, y-radio, x+radio, y+radio, fill="white", outline="")

	# Montañas al fondo y en primer plano.
	lienzo.create_polygon(0, 365, 155, 190, 300, 365, 440, 220, 620, 365,
						  770, 205, 900, 355, 900, 600, 0, 600,
						  fill="#394b72", outline="")
	lienzo.create_polygon(0, 410, 180, 285, 340, 420, 510, 300, 700, 420,
						  830, 285, 900, 350, 900, 600, 0, 600,
						  fill="#253957", outline="")

	# Lago con reflejos cálidos.
	lienzo.create_rectangle(0, 405, ancho, alto, fill="#183b59", outline="")
	for y, x1, x2 in [(425, 390, 525), (445, 330, 570), (470, 370, 535),
					  (495, 285, 610), (520, 355, 550), (548, 300, 595)]:
		lienzo.create_line(x1, y, x2, y, fill="#f6a66f", width=3)
	lienzo.create_oval(420, 400, 480, 416, fill="#ffd166", outline="")

	# Pinos de silueta en las orillas.
	for x, base, escala in [(75, 455, 1.0), (145, 475, 0.75), (795, 460, 0.9), (850, 480, 0.7)]:
		lienzo.create_rectangle(x-5*escala, base-45*escala, x+5*escala, base,
								fill="#172b38", outline="")
		for nivel in range(3):
			punta_y = base - (115 - nivel*24) * escala
			lienzo.create_polygon(x, punta_y, x-31*escala, punta_y+48*escala,
								  x+31*escala, punta_y+48*escala,
								  fill="#102b36", outline="")

	lienzo.create_text(450, 555, text="UN ATARDECER BIEN CHIDO", fill="white",
					   font=("Arial", 20, "bold"))
	ventana.mainloop()


if __name__ == "__main__":
	crear_dibujo()
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-11-20 08:31:19
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-11-20 08:33:10
FilePath: \civerseguridad\proyciverseguridad\prollecto.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
