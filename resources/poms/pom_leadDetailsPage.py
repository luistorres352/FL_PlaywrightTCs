from library.robot_resource_base import RobotResourceBase


class PomLeadDetailsPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_convertButton = "xpath=//*[@id='topButtonRow']/input[@name='convert']"
        self._variables["loc_convertButton"] = self.__loc_convertButton
        self.__locTemplate_btn_btnBySection_leadDetails = "xpath=//tr[.//*[contains(text(),'__SECTION__')]]//input[contains(@value,'__TEXT__')]"
        self._variables["locTemplate_btn_btnBySection_leadDetails"] = self.__locTemplate_btn_btnBySection_leadDetails
        self.__loc_text_header_pLeadDetail = "xpath=//*[contains(text(),'Lead Detail')]"
        self._variables["loc_text_header_pLeadDetail"] = self.__loc_text_header_pLeadDetail
        self.__locTemplate_dropdown_specifcField_pLeadDetail = "xpath=//*[.//*[text()='__FIELD__'] and contains(@class,'form-element')]//input  # Replace __FIELD__ with field name."
        self._variables["locTemplate_dropdown_specifcField_pLeadDetail"] = self.__locTemplate_dropdown_specifcField_pLeadDetail

    def verify_lead_details_page_loaded(self):
        '''Verify Lead Details Page Loaded - MIGRATED\nVerifies Lead Details Page loaded.'''
        self._log_keyword_start("Verify Lead Details Page Loaded")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    element should be visible    ${loc_text_header_pLeadDetail}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "element should be visible", "${loc_text_header_pLeadDetail}")
        return None

    def click_convert_btn_in_lead_details(self):
        '''Click Convert Btn In Lead Details - MIGRATED\nClicks on the 'Convert' button in Lead Details Page.'''
        self._log_keyword_start("Click Convert Btn In Lead Details")
        self._log_step("wait until element is visible    ${loc_convertButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_convertButton}", "${WAIT}")
        self._log_step("${xpath}    Remove String    ${loc_convertButton}    xpath=")
        _result = self.run_step("Remove String", "${loc_convertButton}", "xpath=")
        self.set_var("xpath", _result)
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1s    Execute Javascript    document.evaluate(\"${xpath}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click();")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "Execute Javascript", "document.evaluate(\"${xpath}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click();")
        return None

    def click_btn_in_section_on_lead_details_page(self, section= None, button= None):
        '''Click Btn In Section On Lead Details Page - MIGRATED\nClicks button on lead details page by text of section and button\n*Argument:*\n- ${section} - Text of section to click\n- ${button} - Text of button to click'''
        self._log_keyword_start("Click Btn In Section On Lead Details Page")
        self.set_var("section", section)
        self.set_var("button", button)
        self._log_step("${btnLocator}    Replace String    ${locTemplate_btn_btnBySection_leadDetails}    __SECTION__    ${section}")
        _result = self.run_step("Replace String", "${locTemplate_btn_btnBySection_leadDetails}", "__SECTION__", "${section}")
        self.set_var("btnLocator", _result)
        self._log_step("${btnLocator}    Replace String    ${btnLocator}    __TEXT__    ${button}")
        _result = self.run_step("Replace String", "${btnLocator}", "__TEXT__", "${button}")
        self.set_var("btnLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${btnLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${btnLocator}", "${WAIT}")
        self._log_step("Click Element    ${btnLocator}")
        self.run_step("Click Element", "${btnLocator}")
        return None

    def click_dropdown_by_name_on_lead_details_page(self, txt_name= None):
        '''Click Dropdown By Name On Lead Details Page - MIGRATED\nClick specific dropdown by name on Lead Details page.\n*Argument:*\n- ${txt_name} - Text of dropdown name.'''
        self._log_keyword_start("Click Dropdown By Name On Lead Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${dropdown_specifcField_pLeadDetail}    Replace String    ${locTemplate_dropdown_specifcField_pLeadDetail}    __FIELD__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcField_pLeadDetail}", "__FIELD__", "${txt_name}")
        self.set_var("dropdown_specifcField_pLeadDetail", _result)
        self._log_step("Wait Until Element Is Visible     ${dropdown_specifcField_pLeadDetail}    ${WAIT}    The '${txt_name}' dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_specifcField_pLeadDetail}", "${WAIT}", "The '${txt_name}' dropdown is not visible.")
        self._log_step("Click Element Using Javascript    ${dropdown_specifcField_pLeadDetail}")
        self.run_step("Click Element Using Javascript", "${dropdown_specifcField_pLeadDetail}")
        self._log_step("Sleep    2s  # Wait for dropdown loaded")
        self.run_step("Sleep", "2s", "# Wait for dropdown loaded")
        return None
