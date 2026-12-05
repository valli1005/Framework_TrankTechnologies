class blog:
    def __init__(self,page):
        self.page = page    
    #Blog
        self.Blog = page.locator('(//a[text()="Blog"])[1]')

    #BlogCategory
        self.AppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')
        self.ArtificialIntelligence = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"]')
        self.ContentMaking = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"]')
        self.CRMDevlp = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"]')
        self.DigitalMarketing = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"]')
        self.EcommerceDev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[5]')
        self.EmailMarketing = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"]')
        self.GraphicDesign = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[3]')
        self.SoftwareAndItCom = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"]')
        self.SoftwareDev = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"]')
        self.UiUxDesign = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[5]')
        self.WebDev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[5]')
        self.Category_options = [self.AppDev, self.ArtificialIntelligence, self.ContentMaking, self.CRMDevlp, 
                                 self.DigitalMarketing, self.EcommerceDev, self.EmailMarketing, self.GraphicDesign, 
                                 self.SoftwareAndItCom, self.SoftwareDev, self.UiUxDesign, self.WebDev]

    #BlogLinks
        self.CMSWebsiteDev = page.locator('//a[@href="/cms-website-development-company-in-india"]')
        self.EcommerceDev = page.locator('//a[@href="/ecommerce-web-development-company-in-india"]')
        self.CustomWebAppDev = page.locator('//a[@href="/custom-web-portal-development-company-in-india"]')
        self.IOSDev = page.locator('//a[@href="/ios-mobile-app-development-company-in-india"]')
        self.AndroidDev = page.locator('//a[@href="/android-mobile-app-development-company-in-india"]')
        self.HybridMobDev = page.locator('//a[@href="/hybrid-mobile-app-development-company-in-india"]')
        self.CrossPlatformDev = page.locator('//a[@href="/cross-platform-mobile-app-development-company-in-india"]')
        self.ProgressiveWebAppDev = page.locator('//a[@href="/progressive-web-app-development-company-in-india"]')
        self.Logods = page.locator('//a[@href="/logo-design-company-in-india"]')
        self.Bannerds = page.locator('//a[@href="/banner-design-company-in-india"]')
        self.Packingds = page.locator('//a[@href="/packaging-design-company-in-india"]')
        self.Businessds = page.locator('//a[@href="/business-cards-design-company-in-india"]')
        self.MobileAppds = page.locator('//a[@href="/mobile-app-design-company-in-india"]')
        self.ResponsiveWebds = page.locator('//a[@href="/responsive-web-design-company-in-india"]')
        self.BrandIdentityds = page.locator('//a[@href="/brand-identity-design-services-company-in-india"]')
        self.DownloadPortfolio = page.locator('//a[@href="/assets/trank-profile.pdf"]')
        self.Link_options=[self.CMSWebsiteDev, self.EcommerceDev, self.CustomWebAppDev, self.IOSDev, self.AndroidDev, self.HybridMobDev, 
                           self.CrossPlatformDev, self.ProgressiveWebAppDev, self.Logods, self.Bannerds, self.Packingds, self.Businessds, 
                           self.MobileAppds, self.ResponsiveWebds, self.BrandIdentityds, self.DownloadPortfolio]


    def blog_categories_clicking(self):
        for i in self.Category_options:
            self.Blog.click()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def blog_link_clicking(self):
        for i in self.Link_options:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()