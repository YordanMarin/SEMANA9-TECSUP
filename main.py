import tkinter as tk
from tkinter import ttk, messagebox
import logic # Importamos el archivo logic.py (versión vulnerable)

def buscar():
    # 1. Obtener datos de la interfaz
    busqueda = entry_busqueda.get()
    
    # 2. Llamar a la lógica
    # Le pasamos True para indicar modo vulnerable, aunque tu logic.py
    # actual ya es vulnerable por defecto.
    resultados, query_real, error = logic.realizar_busqueda_producto(busqueda, True)

    # 3. Actualizar interfaz
    
    # Mostrar el query en ROJO (Alerta de seguridad)
    #lbl_query_real.config(text=f"⚠️ QUERY EJECUTADO (INSEGURO):\n{query_real}", fg="red")

    # Limpiar tabla anterior
    for i in tree.get_children():
        tree.delete(i)

    # Manejar errores o llenar la tabla
    if error:
        messagebox.showerror("Error de Base de Datos", error)
    elif resultados:
        for row in resultados:
            tree.insert("", "end", values=row)
    else:
        messagebox.showinfo("Info", "No se encontraron coincidencias.")

# --- CONFIGURACIÓN DE LA UI ---
root = tk.Tk()
root.title("Auditoría de Seguridad: SQL Injection") # Título actualizado
root.geometry("700x500")

# Cabecera
frame_top = tk.Frame(root, pady=20)
frame_top.pack()

tk.Label(frame_top, text="Buscador de Productos (Vulnerable)", font=("Arial", 14, "bold"), fg="red").pack()
tk.Label(frame_top, text="Ingrese nombre o inyección SQL:", font=("Arial", 10)).pack(pady=5)

entry_busqueda = tk.Entry(frame_top, width=50, font=("Consolas", 12)) # Fuente Consolas para ver mejor el código
entry_busqueda.pack(pady=10)

# Botón
btn_buscar = tk.Button(root, text="Ejecutar Consulta", command=buscar, bg="#ffcccc", font=("Arial", 11, "bold"))
btn_buscar.pack(pady=5)

# Feedback educativo (El Query)
#lbl_query_real = tk.Label(root, text="El código SQL resultante aparecerá aquí...", wraplength=650, font=("Consolas", 10), fg="gray")
#lbl_query_real.pack(pady=15)

# Tabla de resultados
frame_tabla = tk.Frame(root)
frame_tabla.pack(expand=True, fill="both", padx=20, pady=10)

columns = ("ID", "Nombre", "Precio", "Stock")
tree = ttk.Treeview(frame_tabla, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120, anchor="center")

scrollbar = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
tree.pack(expand=True, fill="both")

# Iniciar loop
if __name__ == "__main__":
    root.mainloop()