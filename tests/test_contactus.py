import pytest

from pages.contactus import contactus


@pytest.mark.smoke
def test_contactus(page):
    obj = contactus(page)
    obj.contactus_clicking()

@pytest.mark.smoke
def test_contactuslink(page):
    obj = contactus(page)
    obj.contactuslink_clicking()