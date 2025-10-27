import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pageObjects.HomePage import Homepage
from pageObjects.LoginPage import LoginPage


from utilities.customLogger import LogGen
from utilities.readProperties import ReadConfig


class Test_Login:
    logger = LogGen.loggen()  # for logging
    baseURL=ReadConfig.getApplicationURL()

    def test_login(self):
        serv_obj = Service("C:\\Driver\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe")
        self.driver = webdriver.Chrome(service=serv_obj)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        self.hp = Homepage(self.driver)
        self.hp.select_myaccount()
        self.hp.click_login()

        self.lp = LoginPage(self.driver)
        self.lp.setemail("chetan18@.com")
        self.lp.setpassword("12345")
        self.lp.click_login()

        time.sleep(3)
        self.driver.close()
