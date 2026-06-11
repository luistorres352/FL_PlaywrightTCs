from library.robot_resource_base import RobotResourceBase


class PageNewCase(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_txt_title_pNewCase = "xpath=//h2[text()=' New Case']"
        self._variables["loc_txt_title_pNewCase"] = self.__loc_txt_title_pNewCase
        self.__locTemplate_link_lookup_pNewCase = "xpath=//td[contains(@class,'labelCol') and contains(.,'__LABEL__')]/following-sibling::td[1]//a    # Replace __LABEL__ with a label of text box. Account Name, Contact Name, etc"
        self._variables["locTemplate_link_lookup_pNewCase"] = self.__locTemplate_link_lookup_pNewCase
        self.__locTemplate_textBox_info_pNewCase = "xpath=//td[./label[text()='__LABEL__']]/following-sibling::td[1]//span/input[@id]    # Replace __LABEL__ with a label of text box. Account Name, Contact Name, etc"
        self._variables["locTemplate_textBox_info_pNewCase"] = self.__locTemplate_textBox_info_pNewCase
        self.__loc_select_caseOrigin_pNewCase = "xpath=//td[./label[text()='Case Origin']]/following-sibling::td[1]//select"
        self._variables["loc_select_caseOrigin_pNewCase"] = self.__loc_select_caseOrigin_pNewCase
        self.__loc_btn_save_pNewCase = "xpath=//input[@value=' Save ']"
        self._variables["loc_btn_save_pNewCase"] = self.__loc_btn_save_pNewCase

    def verify_new_case_page_loaded(self):
        '''Verify New Case Page Loaded - MIGRATED\nVerifies that New Case page is loaded.'''
        self._log_keyword_start("Verify New Case Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_txt_title_pNewCase}    ${WAIT}    New Case page can't be loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_txt_title_pNewCase}", "${WAIT}", "New Case page can't be loaded.")
        return None

    def click_lookup_link_on_new_case_page(self, txt_label= None):
        '''Click Lookup Link On New Case Page - MIGRATED\nClicks the specific lookup link on New Case page.\n*Argument(s):*\n- ${txt_label} - Label of a text box'''
        self._log_keyword_start("Click Lookup Link On New Case Page")
        self.set_var("txt_label", txt_label)
        self._log_step("${lookupLink_locator}    Replace String    ${locTemplate_link_lookup_pNewCase}    __LABEL__    ${txt_label}")
        _result = self.run_step("Replace String", "${locTemplate_link_lookup_pNewCase}", "__LABEL__", "${txt_label}")
        self.set_var("lookupLink_locator", _result)
        self._log_step("Wait Until Element Is Visible    ${lookupLink_locator}    ${WAIT}    The lookup link of '${txt_label}' is not visible on New Case page.")
        self.run_step("Wait Until Element Is Visible", "${lookupLink_locator}", "${WAIT}", "The lookup link of '${txt_label}' is not visible on New Case page.")
        self._log_step("Click Element    ${lookupLink_locator}")
        self.run_step("Click Element", "${lookupLink_locator}")
        return None

    def is_specific_value_displayed_in_text_box_on_new_case_page(self, txt_label= None, txt_value= None):
        '''Is Specific Value Displayed In Text Box On New Case Page - MIGRATED\nReturns a boolean indicating whether the specific value is displayed in the specific text box on New Case page or not.\n*Argument(s):*\n- ${txt_label} - Label of the text box whose inner value you want to check\n- ${txt_value} - The given correct value to check\n*Returns:*\n- ${isVisible} - (Boolean) True if the specific value is visible in the specific text box on New Case page. False otherwise'''
        self._log_keyword_start("Is Specific Value Displayed In Text Box On New Case Page")
        self.set_var("txt_label", txt_label)
        self.set_var("txt_value", txt_value)
        self._log_step("${textBox_locator}    Replace String    ${locTemplate_textBox_info_pNewCase}    __LABEL__    ${txt_label}")
        _result = self.run_step("Replace String", "${locTemplate_textBox_info_pNewCase}", "__LABEL__", "${txt_label}")
        self.set_var("textBox_locator", _result)
        self._log_step("Wait Until Element Is Visible    ${textBox_locator}    ${WAIT}    The text box of '${txt_label}' is not visible on New Case page.")
        self.run_step("Wait Until Element Is Visible", "${textBox_locator}", "${WAIT}", "The text box of '${txt_label}' is not visible on New Case page.")
        self._log_step("${txt_displayedValue}    Get Element Attribute    ${textBox_locator}    value")
        _result = self.run_step("Get Element Attribute", "${textBox_locator}", "value")
        self.set_var("txt_displayedValue", _result)
        self._log_step("${isVisible}    Run Keyword And Return Status    Should Be Equal As Strings    ${txt_displayedValue}    ${txt_value}    Value of '${txt_label}' isn't '${txt_value}' on New Case page.")
        _result = self.run_step("Run Keyword And Return Status", "Should Be Equal As Strings", "${txt_displayedValue}", "${txt_value}", "Value of '${txt_label}' isn't '${txt_value}' on New Case page.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword    ${isVisible}")
        self.run_step("Return From Keyword", "${isVisible}")
        return None

    def select_case_origin_on_new_case_page(self, txt_option= None):
        '''Select Case Origin On New Case Page - MIGRATED\nSelects case origin option on New Case page.\n*Argument(s):*\n- ${txt_option} - The case origin option you want to select on New Case page'''
        self._log_keyword_start("Select Case Origin On New Case Page")
        self.set_var("txt_option", txt_option)
        self._log_step("Wait Until Element Is Visible    ${loc_select_caseOrigin_pNewCase}    ${WAIT}    The select box of case origin is not visible on New Case page.")
        self.run_step("Wait Until Element Is Visible", "${loc_select_caseOrigin_pNewCase}", "${WAIT}", "The select box of case origin is not visible on New Case page.")
        self._log_step("Select From List    ${loc_select_caseOrigin_pNewCase}    ${txt_option}")
        self.run_step("Select From List", "${loc_select_caseOrigin_pNewCase}", "${txt_option}")
        return None

    def click_save_button_on_new_case_page(self):
        '''Click Save Button On New Case Page - MIGRATED\nClicks 'Save' button on New Case page.'''
        self._log_keyword_start("Click Save Button On New Case Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pNewCase}    ${WAIT}    Save button is not visible on New Case page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pNewCase}", "${WAIT}", "Save button is not visible on New Case page.")
        self._log_step("Click Element    ${loc_btn_save_pNewCase}")
        self.run_step("Click Element", "${loc_btn_save_pNewCase}")
        return None
