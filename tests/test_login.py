import csv
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

#lee los datos de prueba desde el archivo CSV
def leer_datos():
    with open("data/login_invalido.csv", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))

def test_login_exitoso(driver):
    pagina_login = LoginPage(driver)
    pagina_login.abrir()
    pagina_login.login("standard_user", "secret_sauce")

    #validamos la url, el logo y el titulo
    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))
    assert driver.find_element(By.CLASS_NAME, "app_logo").text == "Swag Labs"
    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"

#escenario negativo: se repite una vez por cada fila del CSV
@pytest.mark.parametrize("datos", leer_datos())
def test_login_invalido(driver, datos):
    pagina_login = LoginPage(driver)
    pagina_login.abrir()
    pagina_login.login(datos["usuario"], datos["password"])

    assert datos["mensaje"] in pagina_login.obtener_error()