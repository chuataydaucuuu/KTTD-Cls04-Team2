from locators import SearchLocators as S
from pages.site_page import SitePage


class HomePage(SitePage):
    PATH = "/"

    def load(self):
        self.open()
        return self

    def product_count(self):
        return self.count(S.CARD_TITLES)

    def images_present(self):
        imgs = self.driver.find_elements(*S.CARD_IMAGES)
        return bool(imgs) and all(i.get_attribute("src") for i in imgs)

    def images_loaded(self):
        imgs = self.driver.find_elements(*S.CARD_IMAGES)
        return bool(imgs) and all(
            self.driver.execute_script("return arguments[0].complete && arguments[0].naturalWidth > 0;", i)
            for i in imgs)
