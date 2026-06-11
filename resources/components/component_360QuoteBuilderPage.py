from library.robot_resource_base import RobotResourceBase


class Component360QuoteBuilderPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_c360QuoteBuilder = "xpath=//div[contains(@class, 'slds-text-heading_large') and normalize-space(text())='360 Quote Builder']"
        self._variables["loc_text_header_c360QuoteBuilder"] = self.__loc_text_header_c360QuoteBuilder
        self.__locTemplate_btn_tab_c360QuoteBuilder = "xpath=//a[@role='tab' and @data-label='__TAB__']"
        self._variables["locTemplate_btn_tab_c360QuoteBuilder"] = self.__locTemplate_btn_tab_c360QuoteBuilder
        self.__locTemplate_btn_activeTab_c360QuoteBuilder = "xpath=//a[@role='tab' and @aria-selected='true' and normalize-space(.)='__TAB_NAME__']"
        self._variables["locTemplate_btn_activeTab_c360QuoteBuilder"] = self.__locTemplate_btn_activeTab_c360QuoteBuilder
        self.__loc_dropdown_productsList_c360QuoteBuilder = "xpath=//button[contains(@class,'slds-combobox__input') and @aria-haspopup='listbox']"
        self._variables["loc_dropdown_productsList_c360QuoteBuilder"] = self.__loc_dropdown_productsList_c360QuoteBuilder
        self.__locTemplate_dropdown_specifcProduct_c360QuoteBuilder = "xpath=//span[@class='slds-truncate' and normalize-space(text())='__PRODUCT__']"
        self._variables["locTemplate_dropdown_specifcProduct_c360QuoteBuilder"] = self.__locTemplate_dropdown_specifcProduct_c360QuoteBuilder
        self.__loc_tab_professionalsUnderAccount_c360QuoteBuilder = "xpath=//a[@role='tab' and normalize-space(.)='Professionals Under Account']"
        self._variables["loc_tab_professionalsUnderAccount_c360QuoteBuilder"] = self.__loc_tab_professionalsUnderAccount_c360QuoteBuilder
        self.__loc_dropdown_professionalsList_c360QuoteBuilder = "xpath=//button[@aria-label=\"Search for Professionals to assign\"]"
        self._variables["loc_dropdown_professionalsList_c360QuoteBuilder"] = self.__loc_dropdown_professionalsList_c360QuoteBuilder
        self.__locTemplate_professionalsList_option_c360QuoteBuilder = "xpath=//lightning-base-combobox-item[starts-with(@data-value, '__PROFESSIONAL_NAME__')]"
        self._variables["locTemplate_professionalsList_option_c360QuoteBuilder"] = self.__locTemplate_professionalsList_option_c360QuoteBuilder
        self.__loc_btn_selectProfessional_c360QuoteBuilder = "xpath=//button[normalize-space(text())='Select' and @name='select']"
        self._variables["loc_btn_selectProfessional_c360QuoteBuilder"] = self.__loc_btn_selectProfessional_c360QuoteBuilder
        self.__locTemplate_specifcBtn_c360QuoteBuilder = "xpath=(//button[normalize-space(text())=\"__NAME__\"])[last()]"
        self._variables["locTemplate_specifcBtn_c360QuoteBuilder"] = self.__locTemplate_specifcBtn_c360QuoteBuilder

    def verify_360_quote_builder_page_loaded(self):
        '''Verify 360 Quote Builder Page Loaded - MIGRATED\nVerifies 360 Quote Builder Page loaded.'''
        self._log_keyword_start("Verify 360 Quote Builder Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    60s    1s    Element Should Be Visible    ${loc_text_header_c360QuoteBuilder}")
        self.run_step("Wait Until Keyword Succeeds", "60s", "1s", "Element Should Be Visible", "${loc_text_header_c360QuoteBuilder}")
        return None

    def click_tab_by_name_on_360_quote_builder_page(self, tabname= None):
        '''Click Tab By Name On 360 Quote Builder Page - MIGRATED\nClicks on the tab with the given name (e.g. 'Advertisements', 'Product') on the 360 Quote Builder page.\n*Argument(s):*\n- ${tabName} - Name of the tab.'''
        self._log_keyword_start("Click Tab By Name On 360 Quote Builder Page")
        self.set_var("tabname", tabname)
        self._log_step("${tabLocator}=    Replace String    ${locTemplate_btn_tab_c360QuoteBuilder}    __TAB__    ${tabName}")
        _result = self.run_step("Replace String", "${locTemplate_btn_tab_c360QuoteBuilder}", "__TAB__", "${tabName}")
        self.set_var("tabLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${tabLocator}    timeout=10s")
        self.run_step("Wait Until Element Is Visible", "${tabLocator}", "timeout=10s")
        self._log_step("Click Element    ${tabLocator}")
        self.run_step("Click Element", "${tabLocator}")
        return None

    def verify_tab_is_active_by_name(self, tabname= None):
        '''Verify Tab Is Active By Name - MIGRATED\nVerifies that the tab with the given name is currently active.\n*Argument(s):*\n- ${tabName} - Name of the tab.'''
        self._log_keyword_start("Verify Tab Is Active By Name")
        self.set_var("tabname", tabname)
        self._log_step("${activeTabLocator}=    Replace String    ${locTemplate_btn_activeTab_c360QuoteBuilder}    __TAB_NAME__    ${tabName}")
        _result = self.run_step("Replace String", "${locTemplate_btn_activeTab_c360QuoteBuilder}", "__TAB_NAME__", "${tabName}")
        self.set_var("activeTabLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${activeTabLocator}    10s")
        self.run_step("Wait Until Element Is Visible", "${activeTabLocator}", "10s")
        return None

    def click_the_products_dropdown_on_360_quote_builder_page(self):
        '''Click The Products Dropdown On 360 Quote Builder Page - MIGRATED\nClicks the products listbox on the 360 Quote Builder page.'''
        self._log_keyword_start("Click The Products Dropdown On 360 Quote Builder Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_dropdown_productsList_c360QuoteBuilder}    10s    The product list dropdown is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_dropdown_productsList_c360QuoteBuilder}", "10s", "The product list dropdown is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_dropdown_productsList_c360QuoteBuilder}")
        self.run_step("Click Element Using Javascript", "${loc_dropdown_productsList_c360QuoteBuilder}")
        return None

    def select_the_contact_in_professionals_under_account_section(self):
        '''Select The Contact In Professionals Under Account Section - MIGRATED'''
        self._log_keyword_start("Select The Contact In Professionals Under Account Section")
        self._log_step("Click Element    ${loc_dropdown_professionalsList_c360QuoteBuilder}")
        self.run_step("Click Element", "${loc_dropdown_professionalsList_c360QuoteBuilder}")
        self._log_step("${dropdownContact}=    Replace String    ${locTemplate_professionalsList_option_c360QuoteBuilder}   __PROFESSIONAL_NAME__   ${FIRSTNAME} ${LASTNAME}")
        _result = self.run_step("Replace String", "${locTemplate_professionalsList_option_c360QuoteBuilder}", "__PROFESSIONAL_NAME__", "${FIRSTNAME} ${LASTNAME}")
        self.set_var("dropdownContact", _result)
        self._log_step("Wait Until Element Is Visible    ${dropdownContact}    timeout=10s")
        self.run_step("Wait Until Element Is Visible", "${dropdownContact}", "timeout=10s")
        self._log_step("Click Element    ${dropdownContact}")
        self.run_step("Click Element", "${dropdownContact}")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_selectProfessional_c360QuoteBuilder}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_selectProfessional_c360QuoteBuilder}")
        self._log_step("Click Element    ${loc_btn_selectProfessional_c360QuoteBuilder}")
        self.run_step("Click Element", "${loc_btn_selectProfessional_c360QuoteBuilder}")
        return None

    def click_button_by_name_on_360_quote_builder_page(self, button_name= None):
        '''Click Button By Name On 360 Quote Builder Page - MIGRATED\nClicks a button with the specified visible name.\n*Argument(s):*\n- ${tabName} - Name of the button.'''
        self._log_keyword_start("Click Button By Name On 360 Quote Builder Page")
        self.set_var("button_name", button_name)
        self._log_step("${buttonLocator}=     Replace String    ${locTemplate_specifcBtn_c360QuoteBuilder}   __NAME__    ${button_name}")
        _result = self.run_step("Replace String", "${locTemplate_specifcBtn_c360QuoteBuilder}", "__NAME__", "${button_name}")
        self.set_var("buttonLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${buttonLocator}    timeout=10s")
        self.run_step("Wait Until Element Is Visible", "${buttonLocator}", "timeout=10s")
        self._log_step("Click Element   ${buttonLocator}")
        self.run_step("Click Element", "${buttonLocator}")
        return None

    def select_specific_product_by_name_from_products_list_on_360_quote_builder_page(self, productname= None):
        '''Select Specific Product By Name From Products List On 360 Quote Builder Page - MIGRATED\nSelects a specific product on the 360 Quote Builder page.\n*Argument(s):*\n- ${tabName} - Name of the product.'''
        self._log_keyword_start("Select Specific Product By Name From Products List On 360 Quote Builder Page")
        self.set_var("productname", productname)
        self._log_step("Click The Products Dropdown On 360 Quote Builder Page")
        self.run_step("Click The Products Dropdown On 360 Quote Builder Page")
        self._log_step("sleep   5s")
        self.run_step("sleep", "5s")
        self._log_step("${productLocator}=    Replace String    ${locTemplate_dropdown_specifcProduct_c360QuoteBuilder}    __PRODUCT__    ${productName}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcProduct_c360QuoteBuilder}", "__PRODUCT__", "${productName}")
        self.set_var("productLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${productLocator}")
        self.run_step("Wait Until Element Is Visible", "${productLocator}")
        self._log_step("Click Element   ${productLocator}")
        self.run_step("Click Element", "${productLocator}")
        self._log_step("Wait Until Element Is Visible   ${loc_tab_professionalsUnderAccount_c360QuoteBuilder}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_tab_professionalsUnderAccount_c360QuoteBuilder}", "${WAIT}")
        self._log_step("Click Element   ${loc_tab_professionalsUnderAccount_c360QuoteBuilder}")
        self.run_step("Click Element", "${loc_tab_professionalsUnderAccount_c360QuoteBuilder}")
        self._log_step("Select The Contact In Professionals Under Account Section")
        self.run_step("Select The Contact In Professionals Under Account Section")
        self._log_step("#Select Product From Dropdown    Avvo Base")
        self._log_step("Click Button By Name On 360 Quote Builder Page      Add to Cart")
        self.run_step("Click Button By Name On 360 Quote Builder Page", "Add to Cart")
        return None

    def verify_all_tabs_are_present_on_360_quote_builder_page(self):
        '''Verify All Tabs Are Present On 360 Quote Builder Page - MIGRATED\nVerifies that all expected tabs are present on the 360 Quote Builder page.'''
        self._log_keyword_start("Verify All Tabs Are Present On 360 Quote Builder Page")
        self._log_step("@{expectedTabs}=    Create List    Advertisements    Product    Assign Account    Amendments    Cart")
        _result = self.run_step("Create List", "Advertisements", "Product", "Assign Account", "Amendments", "Cart")
        self.set_var("expectedTabs", _result)
        self._log_step("FOR    ${tab}    IN    @{expectedTabs}")
        self.run_step("FOR", "${tab}", "IN", "@{expectedTabs}")
        self._log_step("${tabXpath}=    Replace String    ${locTemplate_btn_tab_c360QuoteBuilder}    __TAB__    ${tab}")
        _result = self.run_step("Replace String", "${locTemplate_btn_tab_c360QuoteBuilder}", "__TAB__", "${tab}")
        self.set_var("tabXpath", _result)
        self._log_step("Element Should Be Visible    ${tabXpath}")
        self.run_step("Element Should Be Visible", "${tabXpath}")
        self._log_step("END")
        self.run_step("END")
        return None
