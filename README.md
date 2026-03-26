# Sistema de Inventario en Python

Sistema de gestión de inventario desarrollado en Python, que permite administrar productos mediante operaciones CRUD, calcular estadísticas y persistir la información en archivos CSV.

🔗 Repositorio:  
👉 https://github.com/jairosantiago11/proyecto-inventario.git

---

## 🚀 Características

Este proyecto permite:

- ➕ Agregar productos al inventario  
- 📋 Mostrar todos los productos  
- 🔍 Buscar productos por nombre  
- ✏️ Actualizar precio y cantidad  
- ❌ Eliminar productos  
- 📊 Calcular estadísticas del inventario  
- 💾 Guardar inventario en archivo CSV  
- 📂 Cargar inventario desde archivo CSV  
- 🔄 Fusión inteligente de inventarios al cargar datos  

---

## 🧠 Estructura del Proyecto
El sistema está organizado en módulos para separar responsabilidades:
 proyecto-inventario
│
├── app.py # Programa principal (interfaz por consola)
├── servicio.py # Lógica del negocio (CRUD y estadísticas)
├── archivos.py # Manejo de archivos CSV
└── README.md # Documentación del proyecto

---

## ⚙️ Tecnologías utilizadas

- Python 3  
- Manejo de archivos (File Handling)  
- Estructuras de datos:
  - Listas
  - Diccionarios  

---

## ▶️ Cómo ejecutar el proyecto

1. Clona el repositorio:
git clone https://github.com/jairosantiago11/proyecto-inventario.git
2. Accede a la carpeta:
cd proyecto-inventario
3. Ejecuta el programa:
python app.p

---
## 🧾 Formato del archivo CSV

El sistema trabaja con archivos CSV con la siguiente estructura:

nombre,precio,cantidad
Producto1,1000,5
Producto2,2500,10
⚠️ Consideraciones:
El encabezado debe ser exactamente: nombre,precio,cantidad
No se permiten valores negativos
Las filas inválidas serán ignoradas automáticamente

---
## 📊 Estadísticas disponibles
El sistema calcula:

🔢 Total de unidades en inventario
💰 Valor total del inventario
💎 Producto más caro
📦 Producto con mayor stock

Además, muestra el subtotal por cada producto.

---
## Lógica de fusión al cargar CSV

Cuando se carga un archivo CSV, el sistema permite:

Sobrescribir el inventario actual
Fusionar datos, donde:
Si el producto ya existe → suma cantidades y actualiza precio
Si no existe → lo agrega como nuevo
---
## Validaciones implementadas
Control de errores en entrada de datos
Validación de tipos (float, int)
Manejo de archivos inexistentes
Control de formato CSV
Omisión de filas inválidas
---
## Autor
Desarrollado por Jairo Santiago Software Developer en formación (Riwi) Barranquilla, Colombia




