from fastapi import FastAPI, HTTPException
from app.database import crear_tabla, obtener_conexion
from app.schema import ProductoEntrada
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(title="Inventario")
crear_tabla()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/productos")
def listar_productos():
    conexion = obtener_conexion()

    filas = conexion.execute(
        "SELECT id, nombre, precio, cantidad FROM productos"
    ).fetchall()

    conexion.close()

    productos = []

    for fila in filas:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": fila[2],
            "cantidad": fila[3]
        })

    return productos

@app.post("/productos")

def agregar_producto(producto: ProductoEntrada):
    conexion = obtener_conexion()

    cursor = conexion.execute(
        """
        INSERT INTO productos (nombre, precio, cantidad) VALUES  (?, ?, ?)
        
        """,
        (producto.nombre, producto.precio, producto.cantidad)
    )

    conexion.commit()
    nuevo_id = cursor.lastrowid
    conexion.close()

    return {
        "id": nuevo_id,
        "nombre": producto.nombre,
        "precio": producto.precio,
        "cantidad": producto.cantidad,
    }


@app.get("/inventario/resumen")
def resumen_inventario():
    conexion = obtener_conexion()

    fila = conexion.execute(
        "SELECT COALESCE(SUM(cantidad), 0) FROM productos"
    ).fetchone()

    conexion.close()

    return {"unidades_totales": fila[0]}

@app.get("/productos/{producto_id}/cotizar")
def contizar_producto(producto_id: int, cantidad: int):
    if cantidad <= 0:
        raise HTTPException(
            status_code=400,
            detail="La cantidad debe ser mayor a cero"
        )
    
    conexion = obtener_conexion()
    producto = conexion.execute(
        "SELECT id, nombre, precio, cantidad FROM productos WHERE id = ?",
        (producto_id,),
    ).fetchone()
    conexion.close()


    if producto is None:
        raise HTTPException(
            status_code=400, detail="Producto no encontrado")

    if cantidad > producto[3]:
        raise HTTPException(
            status_code=400,
            detail=f"Solo hay {producto[3]} unidades disponibles",
        )

    total = producto[2] * cantidad

    return {
        "producto_id": producto[0],
        "producto": producto[1],
        "cantidad_solicitada": cantidad,
        "precio_unitario": producto[2],
        "total_apagar": total,
    }


@app.put("/productos/{producto_id}")
def actualizar_producto(producto_id: int, producto: ProductoEntrada):
    conexion = obtener_conexion()

    existente = conexion.execute( 
        "UPDATE productos SET nombre = ?, precio = ?, cantidad = ? WHERE id = ?",
        (producto.nombre, producto.precio, producto.cantidad, producto_id)
    ).fetchone()

    conexion.execute(
        "SELECT id FROM productos WHERE id = ?",
                (producto_id,)
    )
    conexion.commit()
        

    return {
        "mensaje" : "Producto actualizado correctamente",
        "producto_id" : producto_id,
        "nombre" : producto.nombre,
        "precio" : producto.precio,
        "cantidad" : producto.cantidad,
    }

    if existente  is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int):
    conexion = obtener_conexion()

    cursor = conexion.execute(
        "DELETE FROM productos WHERE id = ?",
        (producto_id,)
    )

    if cursor.rowcount == 0:
        conexion.close()
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    conexion.commit()
    conexion.close()

    return {"mensaje": "producto eliminado correctamente",
            "producto_id": producto_id
            }


    
def inicio():
    return {"message": "Bienvenido a la API de Inventario"}
