class aboutus:
    def __init__(self,page):
        self.page=page
        self.aboutus=page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]')
        self.country=page.locator('//select[@id="countrySelector"]')
        self.country_list=["USA","UAE","India"]
    def country_click(self): 
         self.aboutus.click()
         for i in self.country_list:                      
            self.page.wait_for_load_state("load")
            self.country.click()
            self.country.select_option(i)
            self.page.wait_for_timeout(5000)