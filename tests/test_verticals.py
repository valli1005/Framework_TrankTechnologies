import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_trading(page):
    obj = verticals(page)
    obj.trading_options_clicking()

@pytest.mark.smoke
def test_retailandecom(page):
    obj = verticals(page)
    obj.retailandecom_options_clicking()

@pytest.mark.smoke
def test_healthcare(page):
    obj = verticals(page)
    obj.healthcare_options_clicking()

@pytest.mark.smoke
def test_fintech(page):
    obj = verticals(page)
    obj.fintech_options_clicking()

@pytest.mark.smoke
def test_customapp(page):
    obj = verticals(page)
    obj.customapp_options_clicking()

