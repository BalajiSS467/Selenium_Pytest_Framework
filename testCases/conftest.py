import datetime
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from dec_selenium_project_2025.utilities.readProperties import ReadConfig
baseURL = ReadConfig.getApplicationURL()

@pytest.fixture()
def setup(browser):
    if browser == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
    else:
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
    driver.get(baseURL)
    driver.maximize_window()
    yield driver  # provide the driver to the test
    driver.quit()


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")



@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser").lower()

#######################################################################
#
def pytest_configure(config):
    # its a hook for adding env info in html report
    config._metadata['Project_name'] = 'Orange HRM'
    config._metadata['Module_name'] = 'Login_Page'
    config._metadata['Tester'] = 'Balaji'


#its hook modify/delete the env info to html report
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)


#specify the report folder location and save with time stamp
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    config.option.htmlpath = project_dir + "\\reports\\" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".html"


