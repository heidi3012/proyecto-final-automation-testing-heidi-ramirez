# Pre-entrega Automation Testing - Heidi Ramirez

## Propósito del proyecto
Automatizar con Selenium y Pytest los flujos principales de https://www.saucedemo.com:
login, navegación del catálogo e interacción con el carrito de compras.

## Tecnologías utilizadas
- Python
- Pytest
- Selenium WebDriver
- pytest-html (reporte HTML)
- Git y GitHub

## Estructura del proyecto
```
tests/
    conftest.py # navegador (fixtures) y login previo
    test_login.py # automatización del login
    test_inventory.py # navegación y verificación del catálogo
    test_carrito.py # interacción con productos y carrito
utils/
    helpers.py # función auxiliar de login con espera explícita
reports/ # reporte HTML
pytest.ini # configuración de pytest
requirements.txt # dependencias
```

## Instalación de dependencias
```
pip install -r requirements.txt
```

## Cómo ejecutar las pruebas
```
python -m pytest
```
Esto corre todos los tests y genera el reporte en `reports/reporte.html`.

## Casos de prueba
| Archivo | Qué valida |
|---|---|
| test_login.py | Login con standard_user, redirección a /inventory.html y encabezado "Products" |
| test_inventory.py | Título de la página, presencia de productos con nombre y precio, menú y filtro visibles |
| test_carrito.py | Agregar un producto, contador del carrito y producto presente en el carrito |

## Autora
Heidi Ramirez