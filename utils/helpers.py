from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

#recibe el driver ya abierto, con los valores por defecto
def login(driver, usuario="standard_user", clave="secret_sauce"):
    pagina_login = LoginPage(driver)
    pagina_login.abrir()
    pagina_login.login(usuario, clave)

    #espera explicita a que cargue el inventario
    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))