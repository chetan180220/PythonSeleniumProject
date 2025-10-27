from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage:

    txtbox_email_ID = "input-email"
    txtbox_password_ID = "input-password"
    txt_Login_xpath = "//input[@value='Login']"

    # Constructor
    def __init__(self, driver):
        self.driver = driver

    # Action methods
    def setemail(self, email):
        txtemail = self.driver.find_element(By.ID, self.txtbox_email_ID)
        txtemail.clear()
        txtemail.send_keys(email)

    def setpassword(self, password):
        txtpassword = self.driver.find_element(By.ID, self.txtbox_password_ID)
        txtpassword.clear()
        txtpassword.send_keys(password)

    def click_login(self):
        self.driver.find_element(By.XPATH, self.txt_Login_xpath).click()
