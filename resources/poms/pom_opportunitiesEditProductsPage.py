from library.robot_resource_base import RobotResourceBase


class PomOpportunitiesEditProductsPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_editProductNextButton = "css=input[value='Next']"
        self._variables["loc_editProductNextButton"] = self.__loc_editProductNextButton
        self.__loc_editProductSaveButton = "css=input[value='Save']"
        self._variables["loc_editProductSaveButton"] = self.__loc_editProductSaveButton
        self.__loc_editSearchProductsBundle = "xpath=//td[./label[contains(text(), 'Bundles')]]/input"
        self._variables["loc_editSearchProductsBundle"] = self.__loc_editSearchProductsBundle
        self.__loc_editSearchProductsAddButton = "css=li.ui-menu-item a button"
        self._variables["loc_editSearchProductsAddButton"] = self.__loc_editSearchProductsAddButton
        self.__loc_editPackageSetupDiscountType = "xpath=//tr[contains(@class, 'dataRow') and ./td[5][contains(., 'Package Setup')]]//select"
        self._variables["loc_editPackageSetupDiscountType"] = self.__loc_editPackageSetupDiscountType
        self.__loc_editPackageSetupDiscountPercent = "xpath=//tr[contains(@class, 'dataRow') and ./td[5][contains(., 'Package Setup')]]//input[contains(@class,'PercentageID')]"
        self._variables["loc_editPackageSetupDiscountPercent"] = self.__loc_editPackageSetupDiscountPercent
        self.__loc_dropdown_essentialsSetup_pOpportunitiesEditProducts = "xpath=//tr[contains(@class, 'dataRow') and ./td[5][contains(., 'Essentials Setup')]]//select"
        self._variables["loc_dropdown_essentialsSetup_pOpportunitiesEditProducts"] = self.__loc_dropdown_essentialsSetup_pOpportunitiesEditProducts
        self.__loc_textbox_essentialsSetup_pOpportunitiesEditProducts = "xpath=//tr[contains(@class, 'dataRow') and ./td[5][contains(., 'Essentials Setup')]]//input[contains(@class,'PercentageID')]"
        self._variables["loc_textbox_essentialsSetup_pOpportunitiesEditProducts"] = self.__loc_textbox_essentialsSetup_pOpportunitiesEditProducts

    def verify_opportunity_edit_product_page_loaded(self):
        '''Verify Opportunity Edit Product Page Loaded - MIGRATED\nVerifies the Opportunity Edit Product Page is displayed.'''
        self._log_keyword_start("Verify Opportunity Edit Product Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_editSearchProductsBundle}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_editSearchProductsBundle}", "${WAIT}")
        self._log_step("Run Keyword If    '${BROWSER.lower()}' == 'firefox' or '${BROWSER.lower()}' == 'ff'    Sleep    3s    # Time for page to load")
        self.run_step("Run Keyword If", "'${BROWSER.lower()}' == 'firefox' or '${BROWSER.lower()}' == 'ff'", "Sleep", "3s", "# Time for page to load")
        return None

    def add_product_in_edit_products_page(self, productname= None):
        '''Add Product In Edit Products Page - MIGRATED\nAdd a product in the Opportunities Edit Products page based on the search term passed in.\n*Argument(s):* ${productName} - String of the search that will be used. The product from the search must have only one results with no different product selections.'''
        self._log_keyword_start("Add Product In Edit Products Page")
        self.set_var("productname", productname)
        self._log_step("Wait Until Element Is Visible    ${loc_editSearchProductsBundle}")
        self.run_step("Wait Until Element Is Visible", "${loc_editSearchProductsBundle}")
        self._log_step("Input Text    ${loc_editSearchProductsBundle}    ${productName}")
        self.run_step("Input Text", "${loc_editSearchProductsBundle}", "${productName}")
        self._log_step("Sleep    3s    # Time for the Please Wait dialog to appear")
        self.run_step("Sleep", "3s", "# Time for the Please Wait dialog to appear")
        self._log_step("Wait Until Element Is Visible    ${loc_editSearchProductsAddButton}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_editSearchProductsAddButton}", "${WAIT}")
        self._log_step("Click Element    ${loc_editSearchProductsAddButton}")
        self.run_step("Click Element", "${loc_editSearchProductsAddButton}")
        self._log_step("Sleep    3s    # Time for the Please Wait dialog to disappear")
        self.run_step("Sleep", "3s", "# Time for the Please Wait dialog to disappear")
        self._log_step("Click Edit Products Next Button")
        self.run_step("Click Edit Products Next Button")
        self._log_step("Run Keyword If    '${BROWSER.lower()}' == 'firefox' or '${BROWSER.lower()}' == 'ff'    Sleep    2s    # Time for Firefox")
        self.run_step("Run Keyword If", "'${BROWSER.lower()}' == 'firefox' or '${BROWSER.lower()}' == 'ff'", "Sleep", "2s", "# Time for Firefox")
        return None

    def click_edit_products_next_button(self):
        '''Click Edit Products Next Button - MIGRATED\nClicks the 'Next' button in the Opportunities Edit Products page.'''
        self._log_keyword_start("Click Edit Products Next Button")
        self._log_step("Wait Until Keyword Succeeds    30s    2s    Click Element    ${loc_editProductNextButton}")
        self.run_step("Wait Until Keyword Succeeds", "30s", "2s", "Click Element", "${loc_editProductNextButton}")
        return None

    def click_edit_products_save_button(self):
        '''Click Edit Products Save Button - MIGRATED\nClicks the 'Save' button in the Opportunities Edit Products page.'''
        self._log_keyword_start("Click Edit Products Save Button")
        self._log_step("Wait Until Element Is Visible    ${loc_editProductSaveButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_editProductSaveButton}")
        self._log_step("Click Element    ${loc_editProductSaveButton}")
        self.run_step("Click Element", "${loc_editProductSaveButton}")
        self._log_step("Wait Until Element Is Not Visible    ${loc_editProductSaveButton}    ${WAIT}")
        self.run_step("Wait Until Element Is Not Visible", "${loc_editProductSaveButton}", "${WAIT}")
        return None

    def add_discount_in_edit_products_page(self):
        '''Add Discount In Edit Products Page - MIGRATED\nFind the charge name with Package Setup, selects the By Percentage option, and adds a 100% percent discount'''
        self._log_keyword_start("Add Discount In Edit Products Page")
        self._log_step("${isPackageSetup}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_editPackageSetupDiscountType}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_editPackageSetupDiscountType}")
        self.set_var("isPackageSetup", _result)
        self._log_step("${dropdownLocator}    Set Variable If    ${isPackageSetup}    ${loc_editPackageSetupDiscountType}    ${loc_dropdown_essentialsSetup_pOpportunitiesEditProducts}")
        _result = self.run_step("Set Variable If", "${isPackageSetup}", "${loc_editPackageSetupDiscountType}", "${loc_dropdown_essentialsSetup_pOpportunitiesEditProducts}")
        self.set_var("dropdownLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${dropdownLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${dropdownLocator}", "${WAIT}")
        self._log_step("Select From List By Value    ${dropdownLocator}    By Percentage")
        self.run_step("Select From List By Value", "${dropdownLocator}", "By Percentage")
        self._log_step("${textboxLocator}    Set Variable If    ${isPackageSetup}    ${loc_editPackageSetupDiscountPercent}    ${loc_textbox_essentialsSetup_pOpportunitiesEditProducts}")
        _result = self.run_step("Set Variable If", "${isPackageSetup}", "${loc_editPackageSetupDiscountPercent}", "${loc_textbox_essentialsSetup_pOpportunitiesEditProducts}")
        self.set_var("textboxLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${textboxLocator}")
        self.run_step("Wait Until Element Is Visible", "${textboxLocator}")
        self._log_step("Clear Element Text    ${textboxLocator}")
        self.run_step("Clear Element Text", "${textboxLocator}")
        self._log_step("Input Text    ${textboxLocator}    100")
        self.run_step("Input Text", "${textboxLocator}", "100")
        self._log_step("Click Edit Products Save Button")
        self.run_step("Click Edit Products Save Button")
        return None
