import tkinter as tk
from tkinter import messagebox, simpledialog, ttk


postres = [
    {"nombre": "Brownie", "ingredientes": ["Harina", "Azúcar", "Chocolate", "Huevos"]},
    {"nombre": "Flan", "ingredientes": ["Leche", "Huevos", "Azúcar", "Vainilla"]},
    {"nombre": "Pay de Limón", "ingredientes": ["Galletas", "Leche condensada", "Limón"]}
]



def mostrar_ingredientes(nombre_postre):
    for p in postres:
        if p["nombre"].lower() == nombre_postre.lower():
            ingredientes = "\n".join(f" - {i}" for i in p["ingredientes"])
            resultado_text.set(f"🍰 Ingredientes de {p['nombre']}:\n{ingredientes}")
            return
    resultado_text.set("❌ Postre no encontrado.")


def agregar_ingredientes(nombre_postre, nuevos_ingredientes):
    for p in postres:
        if p["nombre"].lower() == nombre_postre.lower():
            p["ingredientes"].extend(nuevos_ingredientes)
            resultado_text.set(f"✅ Nuevos ingredientes agregados a {p['nombre']}.")
            return
    resultado_text.set("❌ Postre no encontrado.")


def eliminar_ingredientes(nombre_postre, ingredientes_a_eliminar):
    for p in postres:
        if p["nombre"].lower() == nombre_postre.lower():
            p["ingredientes"] = [i for i in p["ingredientes"] if i not in ingredientes_a_eliminar]
            resultado_text.set(f"✅ Ingredientes eliminados de {p['nombre']}.")
            return
    resultado_text.set("❌ Postre no encontrado.")


def alta_postre(nombre_postre, ingredientes):
    global postres
    for p in postres:
        if p["nombre"].lower() == nombre_postre.lower():
            resultado_text.set("⚠️  El postre ya existe.")
            return
    postres.append({"nombre": nombre_postre, "ingredientes": ingredientes})
    postres.sort(key=lambda x: x["nombre"])
    resultado_text.set(f"✅ Postre '{nombre_postre}' agregado correctamente.")


def baja_postre(nombre_postre):
    global postres
    for p in postres:
        if p["nombre"].lower() == nombre_postre.lower():
            postres.remove(p)
            resultado_text.set(f"✅ Postre '{nombre_postre}' eliminado correctamente.")
            return
    resultado_text.set("❌ Postre no encontrado.")


def eliminar_repetidos():
    global postres
    nombres_vistos = set()
    lista_limpia = []
    for p in postres:
        nombre_lower = p["nombre"].lower()
        if nombre_lower not in nombres_vistos:
            nombres_vistos.add(nombre_lower)
            p["ingredientes"] = list(dict.fromkeys(p["ingredientes"]))
            lista_limpia.append(p)
        else:
            resultado_text.set(f"⚠️ Postre repetido eliminado: {p['nombre']}")
    postres = lista_limpia
    resultado_text.set("✅ Repetidos eliminados correctamente.")


def mostrar_todos():
    if not postres:
        resultado_text.set("📭 No hay postres registrados.")
        return
    texto = "📋 Lista de postres:\n\n"
    for p in postres:
        texto += f"🍨 {p['nombre']}: {', '.join(p['ingredientes'])}\n"
    resultado_text.set(texto)



def pedir_nombre_postre(titulo):
    return simpledialog.askstring("Postre", f"Ingrese el nombre del postre para {titulo}:")


def pedir_ingredientes(mensaje):
    datos = simpledialog.askstring("Ingredientes", mensaje)
    if datos:
        return [i.strip() for i in datos.split(",")]
    return []


def accion_mostrar():
    nombre = pedir_nombre_postre("mostrar ingredientes")
    if nombre:
        mostrar_ingredientes(nombre)


def accion_agregar():
    nombre = pedir_nombre_postre("agregar ingredientes")
    if nombre:
        nuevos = pedir_ingredientes("Ingrese los nuevos ingredientes separados por comas:")
        if nuevos:
            agregar_ingredientes(nombre, nuevos)


def accion_eliminar_ingr():
    nombre = pedir_nombre_postre("eliminar ingredientes")
    if nombre:
        eliminar = pedir_ingredientes("Ingrese los ingredientes a eliminar separados por comas:")
        if eliminar:
            eliminar_ingredientes(nombre, eliminar)


def accion_alta():
    nombre = pedir_nombre_postre("dar de alta")
    if nombre:
        ingredientes = pedir_ingredientes("Ingrese los ingredientes separados por comas:")
        if ingredientes:
            alta_postre(nombre, ingredientes)


def accion_baja():
    nombre = pedir_nombre_postre("dar de baja")
    if nombre:
        baja_postre(nombre)



ventana = tk.Tk()
ventana.title("🍰 Gestor de Postres")
ventana.geometry("600x500")
ventana.configure(bg="#fff8f0")

titulo = tk.Label(ventana, text="GESTOR DE POSTRES", font=("Arial Rounded MT Bold", 20), bg="#fff8f0", fg="#6b3e26")
titulo.pack(pady=10)

frame_botones = tk.Frame(ventana, bg="#fff8f0")
frame_botones.pack(pady=10)

botones = [
    ("📖 Mostrar ingredientes", accion_mostrar),
    ("➕ Agregar ingredientes", accion_agregar),
    ("❌ Eliminar ingredientes", accion_eliminar_ingr),
    ("🍩 Alta de postre", accion_alta),
    ("🗑️ Baja de postre", accion_baja),
    ("♻️ Eliminar repetidos", eliminar_repetidos),
    ("📋 Mostrar todos", mostrar_todos),
]

for texto, comando in botones:
    tk.Button(
        frame_botones,
        text=texto,
        command=comando,
        font=("Arial", 11, "bold"),
        bg="#f7c59f",
        fg="#4b2e05",
        activebackground="#ffb877",
        relief="raised",
        bd=3,
        width=25,
        height=1,
    ).pack(pady=4)

resultado_text = tk.StringVar()
resultado_label = tk.Label(
    ventana, textvariable=resultado_text, bg="#fff8f0", fg="#333", justify="left",
    font=("Consolas", 11), wraplength=550, anchor="w"
)
resultado_label.pack(padx=20, pady=15, fill="both")

salir_btn = tk.Button(
    ventana,
    text="🚪 Salir",
    command=ventana.destroy,
    bg="#f59e42",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
)
salir_btn.pack(pady=10)

ventana.mainloop()
