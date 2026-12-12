from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    #direccion y localizadores de la pagina de login
    URL = "https://www.saucedemo.com/"
    USUARIO = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

    #abre la pagina y espera el campo usuario
    def abrir(self):
        self.driver.get(self.URL)
        self.espera.until(EC.visibility_of_element_located(self.USUARIO))

    #escribe las credenciales y hace click
    def login(self, usuario, password):
        self.driver.find_element(*self.USUARIO).send_keys(usuario)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.BOTON_LOGIN).click()

    #devuelve el mensaje de error (para el caso negativo)
    def obtener_error(self):
        return self.espera.until(EC.visibility_of_element_located(self.MENSAJE_ERROR)).text