import tkinter as tk

ventana = tk.Tk()
ventana.title("CALCULADORA DE EDAD")

label2 = tk.Label(ventana, text="El año actual es 2025")
label2.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

año_de_nacimiento = tk.Label(ventana, text="Ingrese su año de nacimiento:")
año_de_nacimiento.grid(row=1, column=0, padx=10, pady=10)

entrada1 = tk.Entry(ventana)
entrada1.grid(row=1, column=1, padx=10, pady=10)

resultado = tk.Label(ventana, fg="blue")
resultado.grid(row=2, column=0, columnspan=2, pady=10)

def boton_calcular_edad():
    try:
        n1 = int(entrada1.get())
        if 1900 <= n1 <= 2025:
            edad = 2025 - n1
            resultado.config(text=f"Tu edad es: {edad} años")
        else:
            resultado.config(text="Ingrese un año válido (1900-2025)")
    except ValueError:
        resultado.config(text="Por favor ingrese un número válido")

tk.Button(ventana, text="Calcular Edad", command=boton_calcular_edad)\
    .grid(row=3, column=0, columnspan=2, padx=10, pady=10)

ventana.mainloop()
