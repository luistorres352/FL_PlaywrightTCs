from library.robot_resource_base import RobotResourceBase


class PageLeadContact(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_checkbox_byField_pLeadContact = "xpath=//tr[.//*[contains(text(),'__FIELD__')]]//input[contains(@value,'__TEXT__')]    # Replace __FIELD__ with specific field name and replace __TEXT__ with specific text."
        self._variables["locTemplate_checkbox_byField_pLeadContact"] = self.__locTemplate_checkbox_byField_pLeadContact
        self.__locTemplate_btn_buttonByText_pLeadContact = "xpath=//input[contains(@value,'__TEXT__')]     # Replace __TEXT__ with specific button name."
        self._variables["locTemplate_btn_buttonByText_pLeadContact"] = self.__locTemplate_btn_buttonByText_pLeadContact
        self.__loc_text_header_pLeadContact = "xpath=//b[contains(text(),'Lead Contact')]"
        self._variables["loc_text_header_pLeadContact"] = self.__loc_text_header_pLeadContact

    def verify_lead_contact_page_loaded(self):
        '''Verify Lead Contact Page Loaded - MIGRATED\nVerifies lead contact page has loaded'''
        self._log_keyword_start("Verify Lead Contact Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pLeadContact}    ${WAIT}    The lead contact page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pLeadContact}", "${WAIT}", "The lead contact page is not loaded.")
        return None

    def select_option_on_lead_contact_page(self, field= None, option= None):
        '''Select Option On Lead Contact Page - MIGRATED\nSelects option on lead contact page\n*Argument:*\n- ${field} - Field to select\n- ${option} - Option to select'''
        self._log_keyword_start("Select Option On Lead Contact Page")
        self.set_var("field", field)
        self.set_var("option", option)
        self._log_step("${optionLocator}    Replace String    ${locTemplate_checkbox_byField_pLeadContact}    __FIELD__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_byField_pLeadContact}", "__FIELD__", "${field}")
        self.set_var("optionLocator", _result)
        self._log_step("${optionLocator}    Replace String    ${optionLocator}    __TEXT__    ${option}")
        _result = self.run_step("Replace String", "${optionLocator}", "__TEXT__", "${option}")
        self.set_var("optionLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${optionLocator}    ${WAIT}    The select option is not visible on lead contact page.")
        self.run_step("Wait Until Element Is Visible", "${optionLocator}", "${WAIT}", "The select option is not visible on lead contact page.")
        self._log_step("Click Element    ${optionLocator}")
        self.run_step("Click Element", "${optionLocator}")
        return None

    def click_btn_on_lead_contact_page(self, text= None):
        '''Click Btn On Lead Contact Page - MIGRATED\nClicks button on lead contact page by text\n*Argument:*\n- ${text} - Text of button to click'''
        self._log_keyword_start("Click Btn On Lead Contact Page")
        self.set_var("text", text)
        self._log_step("${locator}    Replace String    ${locTemplate_btn_buttonByText_pLeadContact}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_btn_buttonByText_pLeadContact}", "__TEXT__", "${text}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The button is not visible on lead contact page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The button is not visible on lead contact page.")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None
