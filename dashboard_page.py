from selenium.webdriver.common.by import By

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.create_transaction_button = (By.ID, 'createTransactionBtn')

    def click_create_transaction(self):
        self.driver.find_element(*self.create_transaction_button).click()
