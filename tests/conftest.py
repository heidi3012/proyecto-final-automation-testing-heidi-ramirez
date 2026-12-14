import os
import logging
from datetime import datetime
import pytest
import pytest_html
from selenium import webdriver
from utils.helpers import login

logger = logging.getLogger(__name__)

#abre el navegador antes de cada test y lo cierra al final
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    logger.info("Navegador abierto")
    try:
        yield driver
    finally:
        driver.quit()
        logger.info("Navegador cerrado")

#entrega el navegador ya logueado
@pytest.fixture
def driver_logueado(driver):
    login(driver)
    logger.info("Login realizado")
    return driver

#si un test falla, saca captura y la agrega al reporte
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()
    driver = item.funcargs.get("driver")

    if reporte.failed and driver:
        os.makedirs("reports/screenshots", exist_ok=True)
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre = item.name.replace("[", "_").replace("]", "")
        driver.save_screenshot(f"reports/screenshots/{nombre}_{fecha}.png")
        imagen = pytest_html.extras.png(driver.get_screenshot_as_base64())
        reporte.extras = getattr(reporte, "extras", []) + [imagen]
        logger.error("Fallo %s, captura guardada", item.name)