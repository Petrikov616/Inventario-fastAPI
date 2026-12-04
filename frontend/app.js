async function cargarProductos() {
    const response = await fetch("http://127.0.0.1:8000/productos");
    const productos = await response.json();

    const tabla = document.querySelector("#lista-productos");
    tabla.innerHTML = "";

    for (const producto of productos) {
        const fila = document.createElement("tr");
        const estado = producto.stock === 0 ? "Agotado" : "Disponible";

        const valores = [
            producto.id,
            producto.nombre,
            producto.precio,
            producto.cantidad,
            estado,
            "--"
        ];

        for (const valor of valores) {
            const celda = document.createElement("td");
            celda.textContent = valor;
            fila.appendChild(celda);
        }

        tabla.appendChild(fila);
    }

    //Agregar producto

    const formulario =  document.querySelector(".inventory-form");
    formulario.addEventListener("submit", async (event) => {
        event.preventDefault();

        const producto = {
            nombre: document.querySelector("#producto").value.trim(),
            precio: parseFloat(document.querySelector("#precio").value),
            cantidad: Number(document.querySelector("#cantidad").value)
        };

        const respuesta = await fetch("http://127.0.0.1:8000/productos",{
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(producto)
        });

        if(!respuesta.ok){
            const error = await respuesta.json();
            console.error(error);
            alert("No se pudo guardar el producto");
            return;
    }

    const productoGuardado = await respuesta.json();
    console.log("Producto guardado:", productoGuardado);

    formulario.reset();
    await cargarProductos();
});

}

cargarProductos();