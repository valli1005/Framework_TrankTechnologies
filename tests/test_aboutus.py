import pytest

from pages.aboutus import aboutus

@pytest.mark.smoke
def test_aboutus(page):
    obj = aboutus(page)
    obj.country_click()