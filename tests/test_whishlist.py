import unittest

from selenium import webdriver
from pages.whishlist_pages import WhishlistPages
from utils.config import BASE_URL


class TestWhishlist(unittest.TestCase):
    def setUp(self):
        self.driver=webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(BASE_URL)
        self.driver.implicitly_wait(10)

    def test_whishlist(self):
        Collect=WhishlistPages(self)
        Collect.click_Ladies()
        Collect.click_In()
        Collect.click_Top()
        Collect.click_heart()

    def tearDown(self):
        self.driver.quit()


