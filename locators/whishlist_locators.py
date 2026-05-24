
from selenium.webdriver.common.by import By


class WhishlistLocators:

    Submenu_Ladies= (By.XPATH, "//a[contains(text(),'Ladies')]")
    New_In= (By.XPATH, "//a[contains(@href,'/en_in/women/new-arrivals.html')]")
    Top= (By.XPATH, "//h2[contains(text(),'Denim halterneck top')]")
    Heart= (By.XPATH, "//span[contains(text(), 'Saved to favorites')]")