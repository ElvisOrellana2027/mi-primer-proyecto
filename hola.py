import tkinter as tk

ventana = tk.Tk()
ventana.title("ELVIS CON MI PRIMERA CALCULADORA")
ventana.configure(bg="#1e1e2e")  # Fondo oscuro elegante
ventana.resizable(False, False)  # Evita que se deforme al estirar

# Pantalla moderna sin bordes bruscos
pantalla = tk.Entry(
    ventana,
    width=15,
    font=("Segoe UI", 32, "bold"),
    bg="#2b2b3c",
    fg="#ffffff",
    borderwidth=0,
    justify="right",
    insertbackground="white"
)
pantalla.grid(row=0, column=0, columnspan=4, padx=15, pady=(20, 15), ipady=12, sticky="nsew")

def click(valor):
    pantalla.insert(tk.END, valor)

def limpiar():
    pantalla.delete(0, tk.END)

def borrar_uno():
    texto_actual = pantalla.get()
    pantalla.delete(0, tk.END)
    pantalla.insert(0, texto_actual[:-1])

def calcular():
    try:
        resultado = eval(pantalla.get())
        limpiar()
        pantalla.insert(0, str(resultado))
    except:
        limpiar()
        pantalla.insert(0, "Error")

# Conexión con el teclado físico (funciona aunque no hagas clic dentro de la caja)
def tecla_presionada(evento):
    tecla = evento.char
    if tecla in "0123456789+-*/.":
        click(tecla)
    elif evento.keysym in ("Return", "KP_Enter"):      # Tecla Enter
        calcular()
    elif evento.keysym == "BackSpace":   # Tecla Borrar (<-)
        borrar_uno()
    elif evento.keysym == "Escape":      # Tecla Esc
        limpiar()
    return "break"  # Evita que la caja de texto duplique el número si está enfocada

ventana.bind("<Key>", tecla_presionada)
pantalla.bind("<Key>", tecla_presionada)
botones = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("C", 4, 0), ("0", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for texto, fila, col in botones:
    # Colores distintos según el tipo de botón
    if texto == "=":
        color_fondo = "#00b894"   # Verde menta para el igual
        color_activo = "#00cec9"
        accion = calcular
    elif texto == "C":
        color_fondo = "#d63031"   # Rojo suave para borrar
        color_activo = "#ff7675"
        accion = limpiar
    elif texto in "/*-+":
        color_fondo = "#4a4e69"   # Gris azulado para operadores
        color_activo = "#6c757d"
        accion = lambda t=texto: click(t)
    else:
        color_fondo = "#313244"   # Gris oscuro para números
        color_activo = "#45475a"
        accion = lambda t=texto: click(t)

    tk.Button(
        ventana,
        text=texto,
        width=5,
        height=2,
        font=("Segoe UI", 18, "bold"),
        bg=color_fondo,
        fg="#ffffff",
        activebackground=color_activo,
        activeforeground="#ffffff",
        borderwidth=0,
        cursor="hand2",
        command=accion
    ).grid(row=fila, column=col, padx=5, pady=5, sticky="nsew")

ventana.mainloop()
