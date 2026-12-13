class portfolio:
    def __init__(self, page):
        self.page = page
        #Portfolio
        self.Portfolio = page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]')
        self.ICSHomework = page.locator('//a[@href="https://www.icshomework.in/"]')
        self.WingsPharma = page.locator('//a[@href="https://www.wingspharma.com/"]')
        self.ArenaAnimation = page.locator('//a[@href="https://arenasonipat.com/"]')
        self.Home360 = page.locator('//a[@href="https://home360stores.com/"]')
        self.ClubMeetings = page.locator('(//a[text()="View More"])[5]')
        self.CordsCable = page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]')
        self.PortfolioProject_options = [self.ICSHomework, self.WingsPharma, self.ArenaAnimation, self.Home360, self.CordsCable]
    
    def portfolioourprojectsclick(self):
        self.Portfolio.click()
        self.page.wait_for_load_state(state="load")
        self.ClubMeetings.click()
        for portfolio_ourproject_link in self.PortfolioProject_options:
            with self.page.context.expect_page() as new_page_info:
                portfolio_ourproject_link.click()
                new_tab = new_page_info.value
                new_tab.wait_for_load_state("load")
                new_tab.close()
        
