import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService


def make_driver(headless=False, browser=None, size=(1440, 900)):
    """browser: chrome (mặc định) | edge | firefox. Có thể đặt biến môi trường TAYF_BROWSER."""
    browser = (browser or os.getenv("TAYF_BROWSER", "chrome")).lower()
    if browser == "firefox":
        opts = FirefoxOptions()
        if os.getenv("FIREFOX_BIN"):
            opts.binary_location = os.getenv("FIREFOX_BIN")
        if headless:
            opts.add_argument("-headless")
        service = FirefoxService(os.getenv("GECKODRIVER")) if os.getenv("GECKODRIVER") else FirefoxService()
        drv = webdriver.Firefox(options=opts, service=service)
        drv.set_window_size(*size)
        return drv
    if browser == "edge":
        opts = EdgeOptions()
    else:
        opts = ChromeOptions()
        opts.add_experimental_option("prefs", {"credentials_enable_service": False,
                                               "profile.password_manager_enabled": False,
                                               "profile.password_manager_leak_detection": False})
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument(f"--window-size={size[0]},{size[1]}")
    return webdriver.Edge(options=opts) if browser == "edge" else webdriver.Chrome(options=opts)
