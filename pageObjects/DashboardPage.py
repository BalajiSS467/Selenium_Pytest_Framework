from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage():

    link_option_xpath = "//i[@class='oxd-icon bi-caret-down-fill oxd-userdropdown-icon']"
    link_logout_linktext = "Logout"
    dashboard = "//div[@class='oxd-topbar-header-title']//span//h6"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def checkDashboard(self):
        try:
            return self.wait.until(
                EC.visibility_of_element_located((By.XPATH, self.dashboard))
            ).is_displayed()
        except:
            return False

    def click_logout(self):
        self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.link_option_xpath)))
        self.driver.find_element(By.XPATH, self.link_option_xpath).click()
        self.wait.until(
            EC.visibility_of_element_located((By.LINK_TEXT, self.link_logout_linktext)))
        self.driver.find_element(By.LINK_TEXT, self.link_logout_linktext).click()
