class socialmedia:
    def __init__(self, page):
        self.page=page
        self.about=page.locator('(//a[text()="About us"])[1]')
        self.Facebook = page.locator('//a[@href="https://www.facebook.com/TrankTechnologies"]')
        self.LinkedIn = page.locator('//a[@href="https://in.linkedin.com/company/trank-technologies-official"]')
        self.Instagram = page.locator('//a[@href="https://www.instagram.com/tranktechnologies/"]')
        self.Pinterest = page.locator('//a[@href="https://in.pinterest.com/tranktechnologies12/"]')
        self.Twitter = page.locator('//a[@href="https://twitter.com/tranktechno"]')
        self.Youtube = page.locator('//a[@href="https://www.youtube.com/channel/UCWu1Y-tfrXf-Utpaft830Cg"]')
        self.Quora = page.locator('//a[@href="https://www.quora.com/profile/Trank-Technologies-1"]')

    def socialmediapageclick(self):
        self.about.click()
        self.page.wait_for_load_state(state="load")
        self.socialmediaList=[self.Facebook, self.LinkedIn, self.Instagram, self.Pinterest, self.Twitter, self.Youtube, self.Quora]
        for social_media_link in self.socialmediaList:
            with self.page.context.expect_page() as new_page_info:
                social_media_link.click()
                new_tab = new_page_info.value
                new_tab.wait_for_load_state("load")
                new_tab.close()

