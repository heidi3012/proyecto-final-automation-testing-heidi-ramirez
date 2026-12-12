from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

#verificamos si funciona y se agrega producto al carrito
def test_agregar_producto_al_carrito(driver_logueado):
    driver = driver_logueado
    
    #tomamos el nombre y precio del primer producto en el 
    # catalogo antes de agregarlo
    primer_producto = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]
    nombre_esperado = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio_esperado = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    
    #clic en el boton agregar al carrito del primer producto
    boton_agregar = primer_producto.find_element(By.TAG_NAME, "button")
    boton_agregar.click()
    print(f"\nProducto agregado: {nombre_esperado} ({precio_esperado})")

    #verificamos que el contador del carrito se incremente a "1"
    badge_carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    print(f"Contador del carrito: {badge_carrito.text}")
    assert badge_carrito.text == "1", f"Error: Se esperaba un contador en '1' pero se obtuvo '{badge_carrito.text}'"


#verificamos que el producto este en el carrito de compras
def test_verificar_carrito_compras(driver_logueado):
    driver = driver_logueado
    
    #aseguramos que el producto este agregado para esta prueba 
    primer_producto = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]
    nombre_esperado = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio_esperado = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    
    primer_producto.find_element(By.TAG_NAME, "button").click()

    #entramos al carrito de compras haciendo clic en el icono
    icono_carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    icono_carrito.click()
    
    #verificamos que estamos en la URL del carrito
    assert "cart.html" in driver.current_url, "Error: No se redirigió a la página del carrito"

    #Comprobamos que el producto añadido aparezca correctamente en el carrito
    nombre_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_price").text
    
    print(f"En el carrito - Nombre: {nombre_en_carrito} | Precio: {precio_en_carrito}")

    #Vemos que coincidan
    assert nombre_en_carrito == nombre_esperado, "El nombre del producto en el carrito no coincide"
    assert precio_en_carrito == precio_esperado, "El precio del producto en el carrito no coincide"