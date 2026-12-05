import pytest

from pages.socialmedia import socialmedia

@pytest.mark.smoke
def test_socialmediapage(page):
    obj = socialmedia(page)
    obj.socialmediapageclick()        
