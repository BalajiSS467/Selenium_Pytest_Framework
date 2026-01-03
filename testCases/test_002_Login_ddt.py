import os

import pytest

from dec_selenium_project_2025.pageObjects.DashboardPage import DashboardPage
from dec_selenium_project_2025.pageObjects.LoginPage import LoginPage
from dec_selenium_project_2025.utilities.readProperties import ReadConfig
from dec_selenium_project_2025.utilities.customLogger import LogGen
from dec_selenium_project_2025.utilities import XLUtils

class TestLogin:

    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()
    user = ReadConfig.getUsername()
    password = ReadConfig.getPassword()
    project_dir = ReadConfig.getProjectDir()

    testdata_path = project_dir + "\\testdata\\" + "testdata_dec.xlsx"
    screenshot_path = project_dir + "\\screenshots\\" + "test_login.png"

    @pytest.mark.sanity
    def test_login_ddt(self, setup):
        self.logger.info("****** test_002_Login_DDT_started ***** ")
        self.rows=XLUtils.getRowCount(self.testdata_path,'Sheet1')
        lst_status=[]

        self.driver = setup
        self.login = LoginPage(self.driver)

        for r in range(2,self.rows+1):
            self.user = XLUtils.readData(self.testdata_path,sheetName="Sheet1",rownum=r,columnno=1)
            self.password = XLUtils.readData(self.testdata_path,sheetName="Sheet1",rownum=r,columnno=2)
            self.exp = XLUtils.readData(self.testdata_path,sheetName="Sheet1",rownum=r,columnno=3)

            self.login.setUserName(self.user)
            self.login.setPassword(self.password)
            self.login.clickLogin()
            self.logger.info("****** click login button ***** ")

            self.dashboard = DashboardPage(self.driver)
            self.target = self.dashboard.checkDashboard()

            if self.exp == "valid":
                if self.target == True:
                    lst_status.append("PASS")
                    self.dashboard.click_logout()
                else:
                    lst_status.append("FAIL")
                    self.driver.save_screenshot(self.screenshot_path)
            elif self.exp == "invalid":
                if self.target == True:
                    lst_status.append("FAIL")
                    self.driver.save_screenshot(self.screenshot_path)
                    self.dashboard.click_logout()
                else:
                    lst_status.append("PASS")
        # final validation
        assert "FAIL" not in lst_status, "One or more login scenarios failed"

        # if "FAIL" not in lst_status:
        #     assert True
        # else:
        #     assert False



