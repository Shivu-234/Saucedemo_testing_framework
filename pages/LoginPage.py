class LoginPage:
    un="id","user-name"
    pwd="id","password"
    login="id","login-button"
    def __init__(self,driver):
        self.driver=driver

    def enter_username(self,u):
        self.driver.find_element(*LoginPage.un).send_keys(u)

    def enter_password(self,p):
        self.driver.find_element(*LoginPage.pwd).send_keys(p)

    def log(self):
        self.driver.find_element(*LoginPage.login).click()

