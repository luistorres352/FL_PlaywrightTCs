from library.robot_resource_base import RobotResourceBase


class ComponentConvertLeadPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_frame_cConvertLead = "xpath=//div[@class='oneAlohaPage']//iframe"
        self._variables["loc_iframe_frame_cConvertLead"] = self.__loc_iframe_frame_cConvertLead
        self.__loc_text_header_cConvertLeadLegal = "xpath=//div[contains(@class,'PageTitle')]//*[contains(@class,'pageType') and text() = 'Convert Lead']"
        self._variables["loc_text_header_cConvertLeadLegal"] = self.__loc_text_header_cConvertLeadLegal
        self.__loc_checkbox_dontCreateAnOpportunity_cCovertLead = "xpath=//div[@class='requiredInput']//*[contains(@id,'doNotCreateOppty')]"
        self._variables["loc_checkbox_dontCreateAnOpportunity_cCovertLead"] = self.__loc_checkbox_dontCreateAnOpportunity_cCovertLead
        self.__locTemplate_fieldsValueText_cConvertLead = "xpath=//*[contains(text(), '__Field Name__')]/following::*[self::input[@value='__Text__'] or self::span[normalize-space(text())='__Text__'] or (self::select[option[@selected and normalize-space(text())='__Text__']] or self::select[option[@value='__Text__']])][last()]"
        self._variables["locTemplate_fieldsValueText_cConvertLead"] = self.__locTemplate_fieldsValueText_cConvertLead
        self.__locTemplate_btn_specifcBtn_cConvertLead = "xpath=//input[@type='button' and (@value='__NAME__' or contains(@value,'__NAME__'))]"
        self._variables["locTemplate_btn_specifcBtn_cConvertLead"] = self.__locTemplate_btn_specifcBtn_cConvertLead

    def select_iframe_on_convert_lead_page(self):
        '''Select Iframe On Convert Lead Page - MIGRATED\nSelect iframe on edit quote page.'''
        self._log_keyword_start("Select Iframe On Convert Lead Page")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_cConvertLead}    ${WAIT}   The iframe is not displayed on convert lead page.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_cConvertLead}", "${WAIT}", "The iframe is not displayed on convert lead page.")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    2s    Select Frame    ${loc_iframe_frame_cConvertLead}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Select Frame", "${loc_iframe_frame_cConvertLead}")
        return None

    def verify_convert_lead_page_loaded_for_legal(self):
        '''Verify Convert Lead Page Loaded For Legal - MIGRATED\nVerifies Convert Lead Page loaded.'''
        self._log_keyword_start("Verify Convert Lead Page Loaded For Legal")
        self._log_step("Select Iframe On Convert Lead Page")
        self.run_step("Select Iframe On Convert Lead Page")
        self._log_step("wait until keyword succeeds    60s    1s    Element Should Be Visible    ${loc_text_header_cConvertLeadLegal}")
        self.run_step("wait until keyword succeeds", "60s", "1s", "Element Should Be Visible", "${loc_text_header_cConvertLeadLegal}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def is_dont_create_an_opportunity_upon_conversion_checkbox_checked_in_convert_lead_page(self):
        '''Is Dont Create An Opportunity Upon Conversion Checkbox Checked In Convert Lead Page - MIGRATED\nReturns a boolean indicating whether the checkbox is checked or not.\n*Returns:*\n- ${isChecked} - (Boolean) True if the checkbox is checked. False otherwise.'''
        self._log_keyword_start("Is Dont Create An Opportunity Upon Conversion Checkbox Checked In Convert Lead Page")
        self._log_step("Select Iframe On Convert Lead Page")
        self.run_step("Select Iframe On Convert Lead Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_checkbox_dontCreateAnOpportunity_cCovertLead}    ${WAIT}    The checkbox of Don't create an opportunity upon conversion is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_checkbox_dontCreateAnOpportunity_cCovertLead}", "${WAIT}", "The checkbox of Don't create an opportunity upon conversion is not visible.")
        self._log_step("Scroll To Element    ${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self.run_step("Scroll To Element", "${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self._log_step("${isChecked}    Run Keyword And Return Status    Checkbox Should Be Selected    ${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        _result = self.run_step("Run Keyword And Return Status", "Checkbox Should Be Selected", "${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self.set_var("isChecked", _result)
        self._log_step("Return From Keyword    ${isChecked}")
        self.run_step("Return From Keyword", "${isChecked}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_checkbox_of_dont_create_an_opportunity_upon_conversion_in_convert_lead_page(self):
        '''Click Checkbox Of Dont Create An Opportunity Upon Conversion In Convert Lead Page - MIGRATED\nClick the checkbox of Don't create an opportunity upon conversion field in convert lead page.'''
        self._log_keyword_start("Click Checkbox Of Dont Create An Opportunity Upon Conversion In Convert Lead Page")
        self._log_step("Select Iframe On Convert Lead Page")
        self.run_step("Select Iframe On Convert Lead Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_checkbox_dontCreateAnOpportunity_cCovertLead}    ${WAIT}    The checkbox of Don't create an opportunity upon conversion is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_checkbox_dontCreateAnOpportunity_cCovertLead}", "${WAIT}", "The checkbox of Don't create an opportunity upon conversion is not visible.")
        self._log_step("Scroll To Element    ${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self.run_step("Scroll To Element", "${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self._log_step("Click Element Using Javascript    ${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self.run_step("Click Element Using Javascript", "${loc_checkbox_dontCreateAnOpportunity_cCovertLead}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_specific_field_value_by_name_on_convert_lead_page(self, txt_field= None, txt_value= None):
        '''Confirm Specific Field Value By Name On Convert Lead Page - MIGRATED\nConfirms the field value on convert lead page.\n*Argument:*\n- ${txt_field} - Text of field name.\n- ${txt_value} - Text of field value.'''
        self._log_keyword_start("Confirm Specific Field Value By Name On Convert Lead Page")
        self.set_var("txt_field", txt_field)
        self.set_var("txt_value", txt_value)
        self._log_step("Select Iframe On Convert Lead Page")
        self.run_step("Select Iframe On Convert Lead Page")
        self._log_step("${loc_fieldName_covertLeadField_cConvertLead}    Replace String    ${locTemplate_fieldsValueText_cConvertLead}    __Field Name__    ${txt_field}")
        _result = self.run_step("Replace String", "${locTemplate_fieldsValueText_cConvertLead}", "__Field Name__", "${txt_field}")
        self.set_var("loc_fieldName_covertLeadField_cConvertLead", _result)
        self._log_step("${loc_valueName_covertLeadField_cConvertLead}    Replace String    ${loc_fieldName_covertLeadField_cConvertLead}    __Text__    ${txt_value}")
        _result = self.run_step("Replace String", "${loc_fieldName_covertLeadField_cConvertLead}", "__Text__", "${txt_value}")
        self.set_var("loc_valueName_covertLeadField_cConvertLead", _result)
        self._log_step("Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${loc_valueName_covertLeadField_cConvertLead}    ${WAIT}    The '${txt_value}' value of '${txt_field}' field is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_valueName_covertLeadField_cConvertLead}", "${WAIT}", "The '${txt_value}' value of '${txt_field}' field is not visible.")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_button_by_name_on_covert_lead_page(self, txt_name= None):
        '''Click Button By Name On Covert Lead Page - MIGRATED\nClick button by name in new modal.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name On Covert Lead Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Select Iframe On Convert Lead Page")
        self.run_step("Select Iframe On Convert Lead Page")
        self._log_step("${btn_specifcBtn_cConvertLead}    Replace String    ${locTemplate_btn_specifcBtn_cConvertLead}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_cConvertLead}", "__NAME__", "${txt_name}")
        self.set_var("btn_specifcBtn_cConvertLead", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_specifcBtn_cConvertLead}    ${WAIT}    The '${txt_name}' button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_specifcBtn_cConvertLead}", "${WAIT}", "The '${txt_name}' button is not visible.")
        self._log_step("Run Keyword And Ignore Error   Set Focus To Element    ${btn_specifcBtn_cConvertLead}")
        self.run_step("Run Keyword And Ignore Error", "Set Focus To Element", "${btn_specifcBtn_cConvertLead}")
        self._log_step("Click Element Using Javascript    ${btn_specifcBtn_cConvertLead}")
        self.run_step("Click Element Using Javascript", "${btn_specifcBtn_cConvertLead}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
