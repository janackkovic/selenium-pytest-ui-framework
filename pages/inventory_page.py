from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):

    INVENTORY_CONTAINER = (By.ID, "inventory_container")

    def __init__(self, driver):
        super().__init__(driver)

    def is_loaded(self):
        return self.find(self.INVENTORY_CONTAINER).is_displayed()