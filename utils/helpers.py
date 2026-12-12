from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Guardamos la direccion en una variable
URL = "https://www.saucedemo.com/"

#recibe el driver ya abierto con los valores por defecto
def login(driver, usuario="standard_user", clave="secret_sauce"):

    # abre la pagina y espera explicita
    driver.get(URL)
    espera = WebDriverWait(driver, 10)

    # Espera explicita a que el campo usuario este visible
    espera.until(EC.visibility_of_element_located((By.ID, "user-name")))

    driver.find_element(By.ID, "user-name").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    driver.find_element(By.ID, "login-button").click()

    # Espera explicita a que cargue el inventario
    espera.until(EC.url_contains("/inventory.html"))