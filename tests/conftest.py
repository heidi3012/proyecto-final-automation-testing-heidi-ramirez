import pytest
from selenium import webdriver
from utils.helpers import login


@pytest.fixture
def driver():
    #Abre el navegador antes de cada test y lo cierra al terminar
    driver = webdriver.Chrome()
    driver.maximize_window()
        #entrega el navegador al test y cuando el test termina sigue 
        # con "driver.quit". cada test recibe su propio chrome (son independientes) 
        # y si uno falla no afecta a los demas. 
    yield driver
    driver.quit()


@pytest.fixture
def driver_logueado(driver):
    #Entrega ya logueado y parado en el inventario."""
    login(driver)
    return driver