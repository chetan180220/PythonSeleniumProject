import time

from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from pageObjects.HomePage import Homepage
from pageObjects.LoginPage import LoginPage
from utilities import XLUtils
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_Login_DDT():

    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()  # Logger

    path = os.path.abspath(os.curdir)+"\\testData\\test_login.xlsx"


    def test_login_ddt(self,setup):
        self.logger.info("**** Starting test_003_login_Datadriven *******")
        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        lst_status=[]

        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp = Homepage(self.driver)  # HomePage Page Object Class
        self.lp = LoginPage(self.driver)  # LoginPage Page Object Class
        self.ma = AccountRegistrationPage(self.driver)  # MyAccount Page Object class

        for r in range(2,self.rows+1):
            self.hp.select_myaccount()
            self.hp.click_login()

            self.email=XLUtils.readData(self.path,"Sheet1",r,1)
            self.password = XLUtils.readData(self.path, "Sheet1", r, 2)
            self.lp.setemail(self.email)
            self.lp.setpassword(self.password)
            self.lp.click_login()
            time.sleep(3)





