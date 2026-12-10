# Simulador mareomotriz

Esta carpeta contiene el código fuente completo del dashboard. Los cuatro archivos funcionan juntos y se pueden editar con cualquier editor de texto.

| Archivo | Qué puedes modificar |
|---|---|
| [`index.html`](index.html) | Textos, controles, valores iniciales y estructura del dashboard. |
| [`style.css`](style.css) | Distribución en una pantalla, colores y adaptación a móviles. |
| [`model.js`](model.js) | Ecuaciones de Garrett y Cummins, cálculo de resultados y búsqueda de la carga óptima. |
| [`app.js`](app.js) | Interacción de los controles, gráficas, esquema del flujo y exportación a CSV. |

## Probar un cambio

Descarga el repositorio y abre `simulador/index.html` en el navegador. Después de editar un archivo, recarga la página. Si prefieres servirlo por HTTP, ejecuta desde la raíz del repositorio:

```sh
python3 -m http.server 8000 --directory simulador
```

Abre [localhost:8000](http://localhost:8000/) mientras el servidor esté en ejecución. Para revisar la sintaxis de JavaScript con Node.js:

```sh
node --check simulador/model.js
node --check simulador/app.js
```

El [modelo Python](../garrett_cummins.py) y las [12 pruebas del proyecto](../test_garrett_cummins.py) están en la raíz. Son una referencia para contrastar cambios en las ecuaciones del simulador.

Los cambios quedan versionados en GitHub al subirlos al repositorio. Para verlos en el sitio alojado, se publica una nueva versión con esos cuatro archivos.
