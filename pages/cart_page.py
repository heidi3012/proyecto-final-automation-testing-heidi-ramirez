from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    ITEM = (By.CLASS_NAME, "cart_item")
    NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    PRECIO = (By.CLASS_NAME, "inventory_item_price")

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

    #espera el carrito y devuelve nombre y precio del producto
    def obtener_producto(self):
        self.espera.until(EC.url_contains("cart.html"))
        item = self.espera.until(EC.visibility_of_element_located(self.ITEM))
        return item.find_element(*self.NOMBRE).text, item.find_element(*self.PRECIO).text