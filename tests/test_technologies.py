import pytest

from pages.technologies import technology

@pytest.mark.smoke
def test_ecomdev(page):
    obj = technology(page)
    obj.ecomdev_options_clicking()

@pytest.mark.smoke
def test_mobappdev(page):
    obj = technology(page)
    obj.mobappdev_options_clicking()

@pytest.mark.smoke
def test_ai(page):
    obj = technology(page)
    obj.AI_options_clicking()


