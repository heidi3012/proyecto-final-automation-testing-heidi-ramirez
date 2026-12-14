# Proyecto Final Automation Testing - Heidi Ramirez

## Propósito del proyecto
Framework de automatización de pruebas de UI sobre https://www.saucedemo.com y de API sobre https://jsonplaceholder.typicode.com.

## Tecnologías utilizadas
- Python y Pytest
- Selenium WebDriver (pruebas de UI)
- Requests (pruebas de API)
- pytest-html (reportes) y logging
- Git y GitHub

## Estructura del proyecto
```
data/ datos de prueba en CSV
logs/ registro de la ejecución
pages/ Page Object Model (login, inventario, carrito)
reports/ reporte HTML y capturas de pantalla
tests/ casos de prueba y conftest.py
utils/ funciones auxiliares
pytest.ini configuración de pytest
requirements.txt dependencias
```

## Instalación de dependencias
```
python -m pip install -r requirements.txt
```

## Cómo ejecutar las pruebas
```
python -m pytest
```
Se necesita Google Chrome y conexión a internet.

## Casos de prueba
| Archivo | Qué valida |
|---|---|
| test_login.py | Login exitoso y 3 casos negativos leídos desde CSV |
| test_inventory.py | Título, productos con nombre y precio, menú y filtro |
| test_carrito.py | Agregar producto y verificarlo en el carrito |
| test_api.py | GET, POST, DELETE, caso 404 y encadenamiento |

## Cómo interpretar los reportes
- `reports/reporte.html`: se abre en el navegador. Muestra cada test, si pasó (Passed) o falló (Failed) y cuánto tardó.
- `reports/screenshots/`: captura automática cuando falla una prueba de UI, con nombre del test, fecha y hora.
- `logs/ejecucion.log`: pasos de la ejecución. Las líneas `ERROR` indican fallos.

La captura incluida en el repositorio es de un fallo provocado a propósito para verificar esta función.

## Autora
Heidi Ramirez