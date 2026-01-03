from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    txt_username_name = "username"
    txt_password_name = "password"
    btn_login_xpath = "//button[@type='submit']"
    title_login_xpath = "//div//h5[@class='oxd-text oxd-text--h5 orangehrm-login-title']"
    link_forgotPwd_xpath = "//div[contains(@class,'orangehrm-login-forgot')]//p"
    btn_resetwd_xpath = "//div[@class='orangehrm-forgot-password-button-container']//button[2]"
    txt_resetpwdmsg_xpath = "//h6[contains(@class, 'orangehrm-forgot-password-title')]"
    #txt_resetpwdmsg_xpath = "//h6[@class='oxd-text oxd-text--h6 orangehrm-forgot-password-title']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def setUserName(self, userName):
        self.wait.until(
            EC.visibility_of_element_located((By.NAME, self.txt_username_name)))
        self.driver.find_element(By.NAME, self.txt_username_name).send_keys(userName)

    def setPassword(self, password):
        self.wait.until(EC.visibility_of_element_located((By.NAME, self.txt_password_name)))
        self.driver.find_element(By.NAME, self.txt_password_name).send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.btn_login_xpath).click()

    def checkLoginTitle(self):
        try:
            self.wait.until(EC.visibility_of_element_located((By.XPATH, self.title_login_xpath)))
            loginTitle = self.driver.find_element(By.XPATH, self.title_login_xpath).text
            return loginTitle
        except:
            None

    def clickLinkForgotPwd(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.link_forgotPwd_xpath)))
        self.driver.find_element(By.XPATH, self.link_forgotPwd_xpath).click()

    def clickBtnReset(self):
        self.driver.find_element(By.XPATH, self.btn_resetwd_xpath).click()

    def get_resetpwdmessage(self): 
        element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.txt_resetpwdmsg_xpath))
        )
        return element.text



