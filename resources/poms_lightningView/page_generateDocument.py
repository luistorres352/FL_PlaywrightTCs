from library.robot_resource_base import RobotResourceBase


class PageGenerateDocument(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_frame_pGenerateDocument = "xpath=//iframe[contains(@title,'Generate Document') and @scrolling='yes']"
        self._variables["loc_iframe_frame_pGenerateDocument"] = self.__loc_iframe_frame_pGenerateDocument
        self.__loc_text_header_pGenerateDocument = "xpath=//h1[contains(text(),'Generate Document')]"
        self._variables["loc_text_header_pGenerateDocument"] = self.__loc_text_header_pGenerateDocument
        self.__locTemplate_option_fieldName_pGenerateDocument = "xpath=//table[@id='sbDocGenOptions']//tr[contains(.,'__NAME__')]//option[@selected='selected' and text() = '__VALUE__']  # Replace __NAME__ with field name, __VALUE__ with expect value."
        self._variables["locTemplate_option_fieldName_pGenerateDocument"] = self.__locTemplate_option_fieldName_pGenerateDocument
        self.__locTemplate_input_fieldName_pGenerateDocument = "xpath=//table[@id='sbDocGenOptions']//tr[contains(.,'__NAME__')]//input  # Replace __NAME__ with field name."
        self._variables["locTemplate_input_fieldName_pGenerateDocument"] = self.__locTemplate_input_fieldName_pGenerateDocument
        self.__locTemplate_btn_actionBtns_pGenerateDocument = "xpath=//div[contains(@class,'sbButtons')]//button[.='__NAME__']    # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_actionBtns_pGenerateDocument"] = self.__locTemplate_btn_actionBtns_pGenerateDocument
        self.__loc_block_documentOptions_pGenerateDocument = "xpath=//table[@id='sbDocGenOptions']"
        self._variables["loc_block_documentOptions_pGenerateDocument"] = self.__loc_block_documentOptions_pGenerateDocument

    def verify_generate_document_page_loaded(self):
        '''Verify Generate Document Page Loaded - MIGRATED\nVerified generate document page has loaded.'''
        self._log_keyword_start("Verify Generate Document Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${loc_iframe_frame_pGenerateDocument}    ${WAIT}    The generate document iframe is not displayed.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_iframe_frame_pGenerateDocument}", "${WAIT}", "The generate document iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pGenerateDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pGenerateDocument}")
        self._log_step("Wait Until Element Is Visible     ${loc_text_header_pGenerateDocument}    120s    The generate document page is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pGenerateDocument}", "120s", "The generate document page is not displayed.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_document_options_is_displayed_on_generate_document_page(self):
        '''Confirm Document Options Is Displayed On Generate Document Page - MIGRATED\nVerified document options is displayed on generate document page.'''
        self._log_keyword_start("Confirm Document Options Is Displayed On Generate Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pGenerateDocument}    120s    The generate document iframe is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pGenerateDocument}", "120s", "The generate document iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pGenerateDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pGenerateDocument}")
        self._log_step("Wait Until Element Is Visible     ${loc_block_documentOptions_pGenerateDocument}    ${WAIT}    The document options is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_documentOptions_pGenerateDocument}", "${WAIT}", "The document options is not displayed.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_specific_field_is_displayed_on_generate_document_page(self, fieldname= None, txt_value= None):
        '''Confirm Specific Field Is Displayed On Generate Document Page - MIGRATED\nVerify specific field name and its value on the generate document page.\n*Arguments:*\n- ${fieldName} - The label name of field.\n- ${txt_value} - The value of field.'''
        self._log_keyword_start("Confirm Specific Field Is Displayed On Generate Document Page")
        self.set_var("fieldname", fieldname)
        self.set_var("txt_value", txt_value)
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pGenerateDocument}    120s    The generate document iframe is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pGenerateDocument}", "120s", "The generate document iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pGenerateDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pGenerateDocument}")
        self._log_step("${option_fieldName_pGenerateDocument}    Replace String    ${locTemplate_option_fieldName_pGenerateDocument}    __NAME__    ${fieldName}")
        _result = self.run_step("Replace String", "${locTemplate_option_fieldName_pGenerateDocument}", "__NAME__", "${fieldName}")
        self.set_var("option_fieldName_pGenerateDocument", _result)
        self._log_step("${option_fieldName_pGenerateDocument}    Replace String    ${option_fieldName_pGenerateDocument}    __VALUE__    ${txt_value}")
        _result = self.run_step("Replace String", "${option_fieldName_pGenerateDocument}", "__VALUE__", "${txt_value}")
        self.set_var("option_fieldName_pGenerateDocument", _result)
        self._log_step("Wait Until Keyword Succeeds    30s    2s    Page Should Contain Element    ${option_fieldName_pGenerateDocument}")
        self.run_step("Wait Until Keyword Succeeds", "30s", "2s", "Page Should Contain Element", "${option_fieldName_pGenerateDocument}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_field_value_by_name_on_generate_document_page(self, txt_name= None):
        '''Get Field Value By Name On Generate Document Page - MIGRATED\nGet the text of specific field by name on generate document page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt_value} - The text of field value.'''
        self._log_keyword_start("Get Field Value By Name On Generate Document Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pGenerateDocument}    120s    The generate document iframe is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pGenerateDocument}", "120s", "The generate document iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pGenerateDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pGenerateDocument}")
        self._log_step("${input_fieldName_pGenerateDocument}    Replace String    ${locTemplate_input_fieldName_pGenerateDocument}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_fieldName_pGenerateDocument}", "__NAME__", "${txt_name}")
        self.set_var("input_fieldName_pGenerateDocument", _result)
        self._log_step("Wait Until Element Is Visible     ${input_fieldName_pGenerateDocument}    ${WAIT}    The value of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${input_fieldName_pGenerateDocument}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self._log_step("${txt_value}=    Get Value    ${input_fieldName_pGenerateDocument}")
        _result = self.run_step("Get Value", "${input_fieldName_pGenerateDocument}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_specific_button_on_generate_document_page(self, buttonname= None):
        '''Click Specific Button On Generate Document Page - MIGRATED\nClick top right button Generate Document page.\n*Arguments:*\n- ${buttonName} - button name'''
        self._log_keyword_start("Click Specific Button On Generate Document Page")
        self.set_var("buttonname", buttonname)
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pGenerateDocument}    120s    The generate document iframe is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pGenerateDocument}", "120s", "The generate document iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pGenerateDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pGenerateDocument}")
        self._log_step("${btn_actionBtns_locator}    Replace String    ${locTemplate_btn_actionBtns_pGenerateDocument}    __NAME__    ${buttonName}")
        _result = self.run_step("Replace String", "${locTemplate_btn_actionBtns_pGenerateDocument}", "__NAME__", "${buttonName}")
        self.set_var("btn_actionBtns_locator", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_actionBtns_locator}    ${WAIT}    The '${buttonName}' button is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${btn_actionBtns_locator}", "${WAIT}", "The '${buttonName}' button is not displayed.")
        self._log_step("Click Element Using Javascript  ${btn_actionBtns_locator}")
        self.run_step("Click Element Using Javascript", "${btn_actionBtns_locator}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
