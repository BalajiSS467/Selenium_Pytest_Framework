import os
import pytest
from dec_selenium_project_2025.pageObjects.DashboardPage import DashboardPage
from dec_selenium_project_2025.pageObjects.LoginPage import LoginPage
from dec_selenium_project_2025.utilities.readProperties import ReadConfig
from dec_selenium_project_2025.utilities.customLogger import LogGen


class TestLogin:
    logger = LogGen.loggen()
    user = ReadConfig.getUsername()
    password = ReadConfig.getPassword()
    project_dir = ReadConfig.getProjectDir()
    screenshot_path = project_dir + "\\screenshots\\"

    @pytest.mark.sanity
    def test_login(self, setup):
        self.logger.info("****** test_login started ***** ")
        self.driver = setup

        self.login = LoginPage(self.driver)
        self.login.setUserName(self.user)
        self.login.setPassword(self.password)
        self.login.clickLogin()
        self.logger.info("****** click login button ***** ")

        self.dashboard = DashboardPage(self.driver)

        try:
            assert self.dashboard.checkDashboard() is True
            self.logger.info("****** login functionality passed ***** ")
            self.dashboard.click_logout()
            self.logger.info("****** click logout ***** ")
            login_title = self.login.checkLoginTitle()
            assert login_title == "Login"
            self.logger.info("****** successfully logout the application ***** ")

        except AssertionError:
            self.logger.error("****** login functionality failed ***** ")
            self.driver.save_screenshot(os.path.join(self.screenshot_path,"test_login.png"))
            raise  # Important: re-raise so pytest marks test failed
        self.logger.info("****** test_login ended ***** ")

    @pytest.mark.regression
    def test_forgotPassword(self, setup):
        self.logger.info("****** test_forgotPassword started ***** ")
        self.driver = setup

        self.login = LoginPage(self.driver)
        self.login.clickLinkForgotPwd()
        self.login.setUserName(self.user)
        self.login.clickBtnReset()
        resetpwdmessage = self.login.get_resetpwdmessage()

        try:
            assert resetpwdmessage == "Reset Password link sent successfully"
            self.logger.info("****** reset password message verified ***** ")
        except AssertionError:
            self.driver.save_screenshot(os.path.join(self.screenshot_path, "resetpwdmsg.png"))
            self.logger.error("****** forgot password test failed ***** ")
            raise

        self.logger.info("****** test_forgotPassword ended ***** ")
