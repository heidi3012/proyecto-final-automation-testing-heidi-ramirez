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