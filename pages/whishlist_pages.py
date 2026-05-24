
from locators.whishlist_locators import WhishlistLocators

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.action_chains import ActionChains


class WhishlistPages:

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)
        self.action_chains= ActionChains(driver)

    def click_Ladies(self):
        self.wait.until(
            EC.element_to_be_clickable(WhishlistLocators.Submenu_Ladies)
        ).click()



    def click_In(self):
        self.wait.until(
            EC.element_to_be_clickable(WhishlistLocators.New_In)
        ).click()



    def click_Top(self):
        self.wait.until(
            EC.element_to_be_clickable(WhishlistLocators.Top)
        ).click()

    def click_heart(self):
        self.wait.until(
            EC.element_to_be_clickable(WhishlistLocators.Heart)
        ).click()


