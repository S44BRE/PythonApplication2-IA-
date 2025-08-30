import tkinter as tk
from tkinter import ttk, messagebox

def convertir():
    try:
        valor_texto = entry_valor.get().strip()
        if valor_texto == "":
            messagebox.showwarning("Aviso", "Escribe un valor numerico primero")
            return

        valor = float(valor_texto)
        de = combo_de.get()
        a = combo_a.get()

        # Convertir primero a Celsius
        if de == "Fahrenheit":
            celsius = (valor - 32) * 5/9
        elif de == "Kelvin":
            celsius = valor - 273.15
        else:  # Celsius
            celsius = valor

        # De Celsius al destino
        if a == "Fahrenheit":
            resultado = (celsius * 9/5) + 32
        elif a == "Kelvin":
            resultado = celsius + 273.15
        else:  # Celsius
            resultado = celsius

        label_resultado.config(text=f"Resultado: {resultado:.2f} {a}")

    except ValueError:
        messagebox.showerror("Error", "Ingresa un valor numerico valido")

# Ventana principal
root = tk.Tk()
root.title("Conversor de Temperaturas")
root.geometry("320x220")

# Widgets
tk.Label(root, text="Valor a convertir:").pack(pady=5)
entry_valor = tk.Entry(root)
entry_valor.pack()

tk.Label(root, text="De:").pack(pady=5)
combo_de = ttk.Combobox(root, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_de.current(0)
combo_de.pack()

tk.Label(root, text="A:").pack(pady=5)
combo_a = ttk.Combobox(root, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_a.current(1)
combo_a.pack()

btn = tk.Button(root, text="Convertir", command=convertir)
btn.pack(pady=10)

label_resultado = tk.Label(root, text="Resultado:")
label_resultado.pack(pady=5)

root.mainloop()
