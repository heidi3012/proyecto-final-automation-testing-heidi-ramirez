import csv
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

def test_login_exitoso():
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        pagina_login = LoginPage(driver)
        pagina_login.abrir()
        pagina_login.login("standard_user", "secret_sauce")

        #espera y valida que estemos en el inventario
        WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))
        assert "/inventory.html" in driver.current_url

        #validamos el logo y el titulo
        logo = driver.find_element(By.CLASS_NAME, "app_logo")
        assert logo.text == "Swag Labs"

        titulo = driver.find_element(By.CLASS_NAME, "title")
        assert titulo.text == "Products"

    finally:
        driver.quit()

#lee los datos de prueba desde el archivo CSV
def leer_datos():
    with open("data/login_invalido.csv", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))

#escenario negativo: se repite una vez por cada fila del CSV
@pytest.mark.parametrize("datos", leer_datos())
def test_login_invalido(datos):
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        pagina_login = LoginPage(driver)
        pagina_login.abrir()
        pagina_login.login(datos["usuario"], datos["password"])

        #valida que muestre el error esperado
        assert datos["mensaje"] in pagina_login.obtener_error()

    finally:
        driver.quit()