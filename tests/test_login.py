import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Iniciamos el navegador 
def test_login_exitoso():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    try:
        #Navega a la pagina de login de Saucedemo
        driver.get("https://www.saucedemo.com/")

        #Espera que el campo usuario este visible
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "user-name")))
               
        #Buscamos los elementos 
        usuario = driver.find_element(By.ID,"user-name")
        password = driver.find_element(By.ID,"password")
        boton_login = driver.find_element(By.ID,"login-button")

        #Enviamos las credenciales 
        usuario.send_keys("standard_user")
        password.send_keys("secret_sauce")

        #hace la funcion del click
        boton_login.click()

        #espera explicita de hasta 10 segundos para que entre al inventory.html
        WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))

        #Validamos la URL....lee si existe el texto dentro de la url 
        #y "driver.current_url me permite leer el url actual, valida que 
        #estemos en el inventario
        assert "/inventory.html" in driver.current_url

        #validamos Swag Labs (Texto, la informacion que esta dentro de inventory)
        logo = driver.find_element(By.CLASS_NAME, "app_logo")
        assert logo.text == "Swag Labs"

        titulo = driver.find_element(By.CSS_SELECTOR, "[data-test='title']")
        assert titulo.text == "Products"

    finally:
        driver.quit()
