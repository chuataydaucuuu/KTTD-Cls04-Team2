def test_AUTH_08_logout(home):
    assert home.is_logged_in()
    home.logout()
    assert not home.is_logged_in()
