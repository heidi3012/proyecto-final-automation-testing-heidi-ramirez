from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

#verifica que estamos en el inventory y que el titulo es correcto
def test_titulo_inventario(driver_logueado):
    driver = driver_logueado

    #verifica que estemos en el /inventory
    assert "/inventory.html" in driver.current_url

    #verifica que el titulo de la pagina sea el correcto "Swag Labs"
    assert driver.title == "Swag Labs"

    #verifica el encabezado "Products"
    titulo = driver.find_element(By.CSS_SELECTOR, "[data-test='title']")
    assert titulo.text == "Products"


#verifica que hay productos y muestra la lista con nombre y precio del primero
def test_productos_visibles(driver_logueado):
    driver = driver_logueado

    #llamamos a la clase y me crea una lista 
    # que almacena los productos (Comprueba la presencia de productos)
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    print(f"_____elementos____ {len(productos)}")
    assert len(productos) > 0, "_____No hay productos visibles___"

    #recorre la lista y valida cada producto, le indicamos que empiece a enumerar desde 1
    for i, producto in enumerate(productos, start=1):
        nombre_producto = producto.find_element(By.CLASS_NAME, "inventory_item_name").text
        precio_producto = producto.find_element(By.CLASS_NAME, "inventory_item_price").text
        print(f"Producto {i} - Nombre: {nombre_producto} / precio: {precio_producto}")

        #Validamos individualmente cada producto, verificamos que no este vacio 
        assert nombre_producto !="", f"El producto {i} no tiene nombre"
        assert precio_producto !="", f"El producto {i} no tiene precio"


#valida la visibilidad de los elementos de la interfaz
def test_elementos_interfaz(driver_logueado):
    driver = driver_logueado

    #Validacion de la visibilidad del boton menu
    boton_menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert boton_menu.is_displayed(), "El boton del menu no esta visible"

    #Validacion de la visibilidad del filtro
    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed(), "El filtro de productos no esta visible"


