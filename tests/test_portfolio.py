import pytest

from pages.portfolio import portfolio

@pytest.mark.smoke
def test_portfolioourproject(page):
    obj = portfolio(page)
    obj.portfolioourprojectsclick()