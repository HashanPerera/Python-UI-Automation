
def test_login_happy_scenario(login_page):
    # login with standard user credentials
    login_page.login_with_standard_user()

def test_login_invalid_credentials(login_page):
    # login with invalid user credentials
    login_page.login_with_invalid_user()

def test_login_empty_credentials(login_pagecl):
    # login with empty user credentials
    login_page.login_with_empty_user()
    

