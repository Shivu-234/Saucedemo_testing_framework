
from pages.LoginPage import LoginPage
from utilities.loginxlread import read_second_row, third_row

un,psw=read_second_row()
un1,psw1=third_row()

def test_login(browser):
    obj=LoginPage(browser)
    obj.enter_username(un1)
    obj.enter_password(psw1)
    obj.log()

    assert browser.current_url =='https://www.saucedemo.com/inventory.html' , browser.save_screenshot("screenshots/faied.png")



