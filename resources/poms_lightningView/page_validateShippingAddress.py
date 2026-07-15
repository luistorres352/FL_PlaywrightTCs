from library.robot_resource_base import RobotResourceBase


class PageValidateShippingAddress(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_iframe_pValidateShippingAddress = "xpath=//iframe[contains(@name,'vfFrameId') and @scrolling='yes']"
        self._variables["loc_block_iframe_pValidateShippingAddress"] = self.__loc_block_iframe_pValidateShippingAddress
        self.__loc_block_validateAddress_pValidateShippingAddress = "xpath=//h2[@class='mainTitle' and text()='Validate Address/es']"
        self._variables["loc_block_validateAddress_pValidateShippingAddress"] = self.__loc_block_validateAddress_pValidateShippingAddress
        self.__loc_link_validateAddress_pValidateShippingAddress = "xpath=//div[@class='pbBody']/a[text()='Update Validated Address']"
        self._variables["loc_link_validateAddress_pValidateShippingAddress"] = self.__loc_link_validateAddress_pValidateShippingAddress
        self.__locTemplate_text_OriginalValidateMessage_pValidateShippingAddress = "xpath=(//td[contains(@class,'dataCol') and .//h2[.='__HEADER__']]//div[@class='apexp']//td[contains(@class,'dataCell')])  # Replace __HEADER__ with table name, eg, Validated or Original."
        self._variables["locTemplate_text_OriginalValidateMessage_pValidateShippingAddress"] = self.__locTemplate_text_OriginalValidateMessage_pValidateShippingAddress

    def select_validate_address_frame(self):
        '''Select Validate Address Frame - MIGRATED\nSelect frame for Validate address page.'''
        self._log_keyword_start("Select Validate Address Frame")
        self._log_step("Wait Until Element Is Visible      ${loc_block_iframe_pValidateShippingAddress}    ${WAIT}    The iframe is not visible on validate address Page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_iframe_pValidateShippingAddress}", "${WAIT}", "The iframe is not visible on validate address Page.")
        self._log_step("Select Frame    ${loc_block_iframe_pValidateShippingAddress}")
        self.run_step("Select Frame", "${loc_block_iframe_pValidateShippingAddress}")
        return None

    def verify_validate_shipping_address_page_loaded(self):
        '''Verify Validate Shipping Address Page Loaded - MIGRATED\nVerify whether the validate address page loaded.'''
        self._log_keyword_start("Verify Validate Shipping Address Page Loaded")
        self._log_step("Select Validate Address Frame")
        self.run_step("Select Validate Address Frame")
        self._log_step("Wait Until Element Is Visible     ${loc_block_validateAddress_pValidateShippingAddress}    ${WAIT}    The validate address page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_validateAddress_pValidateShippingAddress}", "${WAIT}", "The validate address page is not loaded.")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def is_validate_shipping_address_link_visible_on_validate_shipping_address_page(self):
        '''Is Validate Shipping Address Link Visible On Validate Shipping Address Page - MIGRATED\nReturns a boolean indicating whether the validate shipping address link is visible or not.\n*Returns:*\n- ${isVisible} - (Boolean) True if the validate address link is visible. False otherwise.'''
        self._log_keyword_start("Is Validate Shipping Address Link Visible On Validate Shipping Address Page")
        self._log_step("Select Validate Address Frame")
        self.run_step("Select Validate Address Frame")
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_link_validateAddress_pValidateShippingAddress}    ${WAIT}    The validate address link is not loaded.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_link_validateAddress_pValidateShippingAddress}", "${WAIT}", "The validate address link is not loaded.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword    ${isVisible}")
        self.run_step("Return From Keyword", "${isVisible}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_validate_shipping_address_link_on_validate_shipping_address_page(self):
        '''Click Validate Shipping Address Link On Validate Shipping Address Page - MIGRATED\nClicks Validate Shipping Address Link On Validate Shipping Address page.'''
        self._log_keyword_start("Click Validate Shipping Address Link On Validate Shipping Address Page")
        self._log_step("Select Validate Address Frame")
        self.run_step("Select Validate Address Frame")
        self._log_step("Scroll To Element    ${loc_link_validateAddress_pValidateShippingAddress}")
        self.run_step("Scroll To Element", "${loc_link_validateAddress_pValidateShippingAddress}")
        self._log_step("Wait Until Element Is Visible     ${loc_link_validateAddress_pValidateShippingAddress}    ${WAIT}    The validate address link is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_validateAddress_pValidateShippingAddress}", "${WAIT}", "The validate address link is not loaded.")
        self._log_step("Click Element    ${loc_link_validateAddress_pValidateShippingAddress}")
        self.run_step("Click Element", "${loc_link_validateAddress_pValidateShippingAddress}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_specific_table_message_by_index_on_validate_shipping_address_page(self, txt_header= None, index= 1):
        '''Get Specific Table Message By Index On Validate Shipping Address Page - MIGRATED\nReturns the text of message under given table at given index On Validate Shipping Address page.\n*Argument(s):*\n- ${txt_header} - The table header. eg, Validated or Original.\n- ${index} - The table row.\n*Returns:*\n- ${message} - The table message at given index.'''
        self._log_keyword_start("Get Specific Table Message By Index On Validate Shipping Address Page")
        self.set_var("txt_header", txt_header)
        self.set_var("index", index)
        self._log_step("Select Validate Address Frame")
        self.run_step("Select Validate Address Frame")
        self._log_step("${loc_text_OriginalValidateMessage}    Replace String    ${locTemplate_text_OriginalValidateMessage_pValidateShippingAddress}    __HEADER__    ${txt_header}")
        _result = self.run_step("Replace String", "${locTemplate_text_OriginalValidateMessage_pValidateShippingAddress}", "__HEADER__", "${txt_header}")
        self.set_var("loc_text_OriginalValidateMessage", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_text_OriginalValidateMessage}\\[${index}]   ${WAIT}    The validate address page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_OriginalValidateMessage}\\[${index}]", "${WAIT}", "The validate address page is not loaded.")
        self._log_step("${message}    Get Text    ${loc_text_OriginalValidateMessage}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_text_OriginalValidateMessage}\\[${index}]")
        self.set_var("message", _result)
        self._log_step("Return From Keyword    ${message}")
        self.run_step("Return From Keyword", "${message}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
