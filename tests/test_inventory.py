from pages.inventory_page import InventoryPage

#verifica que estamos en el inventario y el titulo
def test_titulo_inventario(driver_logueado):
    driver = driver_logueado
    inventario = InventoryPage(driver)

    assert "/inventory.html" in driver.current_url
    assert driver.title == "Swag Labs"
    assert inventario.ver(inventario.TITULO).text == "Products"

#verifica que hay productos con nombre y precio
def test_productos_visibles(driver_logueado):
    productos = InventoryPage(driver_logueado).obtener_productos()
    assert len(productos) > 0, "No hay productos"

    for i, (nombre_producto, precio_producto) in enumerate(productos, start=1):
        print(f"Producto {i} - Nombre: {nombre_producto} / precio: {precio_producto}")
        assert nombre_producto != "", f"El producto {i} no tiene nombre"
        assert precio_producto != "", f"El producto {i} no tiene precio"

#valida el menu y el filtro
def test_elementos_interfaz(driver_logueado):
    inventario = InventoryPage(driver_logueado)

    assert inventario.ver(inventario.BOTON_MENU).is_displayed()
    assert inventario.ver(inventario.FILTRO).is_displayed()