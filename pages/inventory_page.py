from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    PRECIO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    FILTRO = (By.CLASS_NAME, "product_sort_container")
    CONTADOR = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

    #espera que el elemento este visible y lo devuelve
    def ver(self, localizador):
        return self.espera.until(EC.visibility_of_element_located(localizador))

    #devuelve una lista con nombre y precio de cada producto
    def obtener_productos(self):
        productos = self.espera.until(EC.visibility_of_all_elements_located(self.PRODUCTOS))
        return [(p.find_element(*self.NOMBRE).text, p.find_element(*self.PRECIO).text) for p in productos]

    def agregar_primer_producto(self):
        self.ver(self.PRODUCTOS).find_element(By.TAG_NAME, "button").click()

    def ir_al_carrito(self):
        self.ver(self.ICONO_CARRITO).click()