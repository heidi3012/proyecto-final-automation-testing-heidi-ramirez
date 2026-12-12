from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

#verificamos que el contador suba al agregar
def test_agregar_producto_al_carrito(driver_logueado):
    inventario = InventoryPage(driver_logueado)
    inventario.agregar_primer_producto()

    assert inventario.ver(inventario.CONTADOR).text == "1"

#verificamos que el producto este en el carrito
def test_verificar_carrito_compras(driver_logueado):
    inventario = InventoryPage(driver_logueado)
    nombre_esperado, precio_esperado = inventario.obtener_productos()[0]

    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    nombre_en_carrito, precio_en_carrito = CartPage(driver_logueado).obtener_producto()
    assert nombre_en_carrito == nombre_esperado
    assert precio_en_carrito == precio_esperado