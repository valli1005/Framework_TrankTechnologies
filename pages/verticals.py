class verticals:
    def __init__(self,page):
        self.page = page
   
    #Verticals
        self.vr = page.locator('(//a[text()="Verticals"])[1]')
    #Trading
        self.tr = page.locator('//strong[text()="Trading"]')
        self.Stocktr = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
        self.Papertr = page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
        self.CFDtr = page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
        self.TradingAppDevtr = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.Algotr = page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        self.TradingSoftwareDevtr = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.WebPortaltr = page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')

        self.trading_options = [self.Stocktr , self.Papertr, self.CFDtr, self.TradingAppDevtr, self.Algotr, 
                                self.TradingSoftwareDevtr, self.WebPortaltr]
    #RetailandEcommerce
        self.RetailEcom = page.locator('//strong[text()="Retail and Ecommerce"]')   
        self.EcomWebsiteDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.EcomAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
        self.retailEcommerce_options = [self.EcomWebsiteDev, self.EcomAppDev]

    #HealthCare
        self.Healthcare = page.locator('//strong[text()="Healthcare"]')
        self.DietAndNutri = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.HealthTrackingapp = page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        self.healthcare_options = [self.DietAndNutri, self.HealthTrackingapp]

    #Fintech
        self.Fintech = page.locator('//strong[text()="Fintech"]')
        self.Pos = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.Crypto = page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
        self.fintech_options = [self.Pos, self.Crypto]

    #CustomApplication
        self.CustomApp = page.locator('//strong[text()="Custom App"]')
        self.DesktopAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.HRMDev = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.Tarvel = page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
        self.DatingAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        self.CRMDevUSA = page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
        self.CRMDev = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.ERPAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        self.ELearning = page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
        self.RealEstate = page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
        self.customApp_options = [self.DesktopAppDev, self.HRMDev, self.Tarvel, self.DatingAppDev, self.CRMDevUSA, self.CRMDev, 
                                  self.ERPAppDev, self.ELearning, self.RealEstate]

    #Aboutus
        self.about = page.locator('(//a[text()="About us"])[1]')

   

    def trading_options_clicking(self):
        for i in self.trading_options:
            self.vr.hover()
            self.tr.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def retailandecom_options_clicking(self):
        for i in self.retailEcommerce_options:
            self.vr.hover()
            self.RetailEcom.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def healthcare_options_clicking(self):
        for i in self.healthcare_options:
            self.vr.hover()
            self.Healthcare.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def fintech_options_clicking(self):
        for i in self.fintech_options:
            self.vr.hover()
            self.Fintech.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def customapp_options_clicking(self):
        for i in self.customApp_options:
            self.vr.hover()
            self.CustomApp.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()






    