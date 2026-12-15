from pages.site_page import SitePage


class WishlistPage(SitePage):
    PATH = "/wishlist"

    def has_book(self, name, timeout=6):
        return self.has_any_text([name], timeout)
