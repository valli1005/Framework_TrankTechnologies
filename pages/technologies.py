class technology:
    def __init__(self, page):
        self.page = page
#Technologies
        self.Technology = page.locator('(//a[text()="Technologies"])[1]')
            
#EcommerceDevelopment
        self.EcomDev = page.locator('//strong[text()="eCommerce Development"]')
        self.MangetoDev = page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
        self.CodeigniterDev = page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
        self.BigCommerce = page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        self.CSCartDev = page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
        self.NopCom = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.LaravelDev = page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
        self.DrupalDev = page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
        self.JoomlaDev = page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
        self.ExpressJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')
        self.OpenCartDev = page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
        self.WordPressDev = page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
        self.ShopifyDev = page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
        self.NodeJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
        self.WooCom = page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
        self.PrestashopDev = page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
        self.WixDev = page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
        self.ReactJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
        self.ecomdev_options = [self.MangetoDev, self.CodeigniterDev, self.BigCommerce, self.CSCartDev, self.NopCom, self.LaravelDev, 
                                        self.DrupalDev, self.JoomlaDev, self.ExpressJSDev, self.OpenCartDev, self.WordPressDev, self.ShopifyDev, 
                                        self.NodeJSDev, self.WooCom, self.PrestashopDev, self.WixDev, self.ReactJSDev]

#MobileAppDevelopment
        self.MobAppDev = page.locator('//strong[text()="Mobile App Development"]')
        self.ReactActive = page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.Xamarin = page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.Flutter = page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.Swift = page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.Enterprise = page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.Kotlin = page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.Ionic = page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.AppointmentBooking = page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
        self.mobAppDev_options = [self.ReactActive, self.Xamarin, self.Flutter, self.Swift, self.Enterprise, self.Kotlin, 
                                          self.Ionic, self.AppointmentBooking]
        
#ArtificialIntelligence
        self.AI = page.locator('//strong[text()="Artificial Intelligence"]')
        

    def ecomdev_options_clicking(self):
            for i in self.ecomdev_options:
                self.Technology.hover()
                self.EcomDev.hover()
                i.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()
    
    def mobappdev_options_clicking(self):
        for i in self.mobAppDev_options:
            self.Technology.hover()
            self.MobAppDev.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
    
    def AI_options_clicking(self):
        self.Technology.hover()
        self.AI.click()
        self.page.wait_for_load_state("load")
        self.page.go_back()