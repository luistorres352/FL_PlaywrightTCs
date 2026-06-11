from library.robot_resource_base import RobotResourceBase


class PageStoreCheckout(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pStoreCheckout = "xpath=//h1[contains(.,'Store Checkout')]"
        self._variables["loc_text_header_pStoreCheckout"] = self.__loc_text_header_pStoreCheckout
        self.__locTemplate_input_textboxByTtle_pStoreCheckout = "xpath=(//div[./label[contains(.,'__TEXT__')]]/input)"
        self._variables["locTemplate_input_textboxByTtle_pStoreCheckout"] = self.__locTemplate_input_textboxByTtle_pStoreCheckout
        self.__loc_dropdown_paymentType_pStoreCheckout = "xpath=//div[contains(@class,'row')][.//span[contains(text(),'PAYMENT TYPE')]]/div/span[contains(@class,'select')]"
        self._variables["loc_dropdown_paymentType_pStoreCheckout"] = self.__loc_dropdown_paymentType_pStoreCheckout
        self.__loc_dropdown_expirationDate_pStoreCheckout = "xpath=(//div[contains(@class,'row')][.//span[contains(.,'EXPIRATION DATE')]]//span[contains(@class,'required-select')])"
        self._variables["loc_dropdown_expirationDate_pStoreCheckout"] = self.__loc_dropdown_expirationDate_pStoreCheckout
        self.__locTemplate_checkbox_byTtle_pStoreCheckout = "xpath=//div[./label[contains(@for,'__TEXT__')]]//input"
        self._variables["locTemplate_checkbox_byTtle_pStoreCheckout"] = self.__locTemplate_checkbox_byTtle_pStoreCheckout
        self.__loc_btn_placeOrder_pStoreCheckout = "xpath=//input[@value='PLACE ORDER']"
        self._variables["loc_btn_placeOrder_pStoreCheckout"] = self.__loc_btn_placeOrder_pStoreCheckout
        self.__loc_text_checkoutComplete_pStoreCheckout = "xpath=//h4[contains(text(),'Success')]"
        self._variables["loc_text_checkoutComplete_pStoreCheckout"] = self.__loc_text_checkoutComplete_pStoreCheckout
        self.__locTemplate_option_dropdownOption_pStoreCheckout = "xpath=//span[contains(text(),'__TEXT__') and contains(@class,'option')]"
        self._variables["locTemplate_option_dropdownOption_pStoreCheckout"] = self.__locTemplate_option_dropdownOption_pStoreCheckout
        self.__locTemplate_option_paymentType_pStoreCheckout = "xpath=//span[contains(@class,'option') and contains(text(),'__TEXT__')]"
        self._variables["locTemplate_option_paymentType_pStoreCheckout"] = self.__locTemplate_option_paymentType_pStoreCheckout

    def verify_store_checkout_page_loaded(self):
        '''Verify Store Checkout Page Loaded - MIGRATED\nVerifies store checkout page loaded'''
        self._log_keyword_start("Verify Store Checkout Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pStoreCheckout}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pStoreCheckout}", "${WAIT}")
        return None

    def enter_required_info_on_store_checkout_page(self):
        '''Enter Required Info On Store Checkout Page - MIGRATED\nEnters required info on store checkout page'''
        self._log_keyword_start("Enter Required Info On Store Checkout Page")
        self._log_step("@{inputFields}    Create List    Phone    NAME ON CARD    CARD NUMBER    CVV    Address")
        _result = self.run_step("Create List", "Phone", "NAME ON CARD", "CARD NUMBER", "CVV", "Address")
        self.set_var("inputFields", _result)
        self._log_step("@{checkboxes}    Create List    payment    agree")
        _result = self.run_step("Create List", "payment", "agree")
        self.set_var("checkboxes", _result)
        self._log_step("@{dropdownFields}    Create List    Payment Type    Card Expiry Month    Card Expiry Year")
        _result = self.run_step("Create List", "Payment Type", "Card Expiry Month", "Card Expiry Year")
        self.set_var("dropdownFields", _result)
        self._log_step("FOR    ${field}    IN    @{dropdownFields}")
        self.run_step("FOR", "${field}", "IN", "@{dropdownFields}")
        self._log_step("Select Option On Store Checkout Page    ${field}    ${DF_INFO_DICT[\"${field}\"]}")
        self.run_step("Select Option On Store Checkout Page", "${field}", "${DF_INFO_DICT[\"${field}\"]}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("FOR    ${field}    IN    @{inputFields}")
        self.run_step("FOR", "${field}", "IN", "@{inputFields}")
        self._log_step("${locator}    Replace String    ${locTemplate_input_textboxByTtle_pStoreCheckout}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_input_textboxByTtle_pStoreCheckout}", "__TEXT__", "${field}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("${fieldName}    Set Variable If    \"${field}\" == \"CVV\"    ${field}    \"${field}\" == \"NAME ON CARD\"    Name on Card    ${field.title()}")
        _result = self.run_step("Set Variable If", "\"${field}\" == \"CVV\"", "${field}", "\"${field}\" == \"NAME ON CARD\"", "Name on Card", "${field.title()}")
        self.set_var("fieldName", _result)
        self._log_step("${locator}    Set Variable If    \"${field}\" == \"Address\"    ${locator}\\[2]    ${locator}")
        _result = self.run_step("Set Variable If", "\"${field}\" == \"Address\"", "${locator}\\[2]", "${locator}")
        self.set_var("locator", _result)
        self._log_step("Input Text    ${locator}    ${DF_INFO_DICT[\"${fieldName}\"]}")
        self.run_step("Input Text", "${locator}", "${DF_INFO_DICT[\"${fieldName}\"]}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("FOR    ${field}    IN    @{checkboxes}")
        self.run_step("FOR", "${field}", "IN", "@{checkboxes}")
        self._log_step("${locator}    Replace String    ${locTemplate_checkbox_byTtle_pStoreCheckout}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_byTtle_pStoreCheckout}", "__TEXT__", "${field}")
        self.set_var("locator", _result)
        self._log_step("${xpath}    Remove String    ${locator}    xpath=")
        _result = self.run_step("Remove String", "${locator}", "xpath=")
        self.set_var("xpath", _result)
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    2s    Execute Javascript    document.evaluate(\"${xpath}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click();")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Execute Javascript", "document.evaluate(\"${xpath}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click();")
        self._log_step("END")
        self.run_step("END")
        return None

    def click_place_order_btn_on_store_checkout_page(self):
        '''Click Place Order Btn On Store Checkout Page - MIGRATED\nClicks place order button on store checkout page'''
        self._log_keyword_start("Click Place Order Btn On Store Checkout Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_placeOrder_pStoreCheckout}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_placeOrder_pStoreCheckout}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_placeOrder_pStoreCheckout}")
        self.run_step("Click Element", "${loc_btn_placeOrder_pStoreCheckout}")
        self._log_step("Sleep    10s    Wait for order to submit")
        self.run_step("Sleep", "10s", "Wait for order to submit")
        return None

    def confirm_checkout_complete_is_displayed_on_store_checkout_page(self):
        '''Confirm Checkout Complete Is Displayed On Store Checkout Page - MIGRATED\nReturns boolean whther checkout complete text is displayed or not\n*Returns:*\n- ${isDisplayed} - Complete message displayed or not'''
        self._log_keyword_start("Confirm Checkout Complete Is Displayed On Store Checkout Page")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Keyword Succeeds    120s    5s    Element Should Be Visible    ${loc_text_checkoutComplete_pStoreCheckout}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "120s", "5s", "Element Should Be Visible", "${loc_text_checkoutComplete_pStoreCheckout}")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        return None

    def select_option_on_store_checkout_page(self, dropdown= None, option= None):
        '''Select Option On Store Checkout Page - MIGRATED\nSelects option in dropdown according to given text on checkout page\n*Argument:*\n- ${dropdown} - Text of dropdown to select option\n- ${option} - Text of option to select'''
        self._log_keyword_start("Select Option On Store Checkout Page")
        self.set_var("dropdown", dropdown)
        self.set_var("option", option)
        self._log_step("${dropdownLocator}    Set Variable If    \"${dropdown}\" == \"Payment Type\"    ${loc_dropdown_paymentType_pStoreCheckout}    \"${dropdown}\" == \"Card Expiry Month\"    ${loc_dropdown_expirationDate_pStoreCheckout}[2]    ${loc_dropdown_expirationDate_pStoreCheckout}\\[3]")
        _result = self.run_step("Set Variable If", "\"${dropdown}\" == \"Payment Type\"", "${loc_dropdown_paymentType_pStoreCheckout}", "\"${dropdown}\" == \"Card Expiry Month\"", "${loc_dropdown_expirationDate_pStoreCheckout}[2]", "${loc_dropdown_expirationDate_pStoreCheckout}\\[3]")
        self.set_var("dropdownLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${dropdownLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${dropdownLocator}", "${WAIT}")
        self._log_step("Click Element    ${dropdownLocator}")
        self.run_step("Click Element", "${dropdownLocator}")
        self._log_step("${optionLocator}    Set Variable If    \"${dropdown}\" == \"Payment Type\"    ${locTemplate_option_paymentType_pStoreCheckout}    ${locTemplate_option_dropdownOption_pStoreCheckout}")
        _result = self.run_step("Set Variable If", "\"${dropdown}\" == \"Payment Type\"", "${locTemplate_option_paymentType_pStoreCheckout}", "${locTemplate_option_dropdownOption_pStoreCheckout}")
        self.set_var("optionLocator", _result)
        self._log_step("${optionLocator}    Replace String    ${optionLocator}    __TEXT__    ${option}")
        _result = self.run_step("Replace String", "${optionLocator}", "__TEXT__", "${option}")
        self.set_var("optionLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${optionLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${optionLocator}", "${WAIT}")
        self._log_step("Click Element    ${optionLocator}")
        self.run_step("Click Element", "${optionLocator}")
        self._log_step("Sleep    3s    Wait for fields to update")
        self.run_step("Sleep", "3s", "Wait for fields to update")
        return None
