import pytest

from pages.blog import blog


@pytest.mark.smoke
def test_blog(page):
    obj = blog(page)
    obj.blog_categories_clicking()

@pytest.mark.smoke
def test_bloglink(page):
    obj = blog(page)
    obj.blog_link_clicking()