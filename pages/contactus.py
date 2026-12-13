class contactus:
    def __init__(self,page):
        self.page = page

    #ContactUs
        self.ContactUs = page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
    
    #Contact Details
        self.Name = page.locator('(//input[@name="name"])[2]')
        self.Email = page.locator('(//input[@name="email"])[2]')
        self.SendOtp = page.locator('(//button[text()="Send OTP"])[2]')
        self.EnterOtp = page.locator('(//input[@name="otp"])[2]')
        self.Company = page.locator('(//input[@name="company"])[2]')
        self.Service = page.locator('(//select[@name="service"])[2]')
        self.Phone = page.locator('(//input[@name="phone"])[2]')
        self.Message = page.locator('(//textarea[@name="message"])[2]')

    #ContactUsLinks
        self.WebAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/web-development-company"]')
        self.CMSDev = page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.EcomWebDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
        self.CustomWebDev = page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.AppDevelopment = page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
        self.IosAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.AndroidAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
        self.HybridMobAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.CrossPlatformAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
        self.ProgressiveAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')
        self.GraphicDs = page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
        self.LogoDesign = page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.BannerDesign = page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.PackingDesign = page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.BussinessCardDesign  = page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')
        self.ContactUsLink_Options = [self.WebAppDev, self.CMSDev, self.EcomWebDev, self.CustomWebDev, self.AppDevelopment, self.IosAppDev, 
                                      self.AndroidAppDev, self.HybridMobAppDev, self.CrossPlatformAppDev, self.ProgressiveAppDev,
                                        self.GraphicDs, self.LogoDesign, self.BannerDesign, self.PackingDesign,self.BussinessCardDesign]

    def contactus_clicking(self):
        self.ContactUs.click()
        self.Name.type("Valli")
        self.Email.type("valli1005v@gmail.com")
        self.SendOtp.click()
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.EnterOtp.type("1111")
        self.Company.type("FIS")
        self.Service.select_option("Web Development")
        self.Phone.type("1234567890")
        self.Message.type("Course details required")
        self.page.wait_for_timeout(5000)
 
    def contactuslink_clicking(self):
        for i in self.ContactUsLink_Options:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()   
