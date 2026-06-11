from library.robot_resource_base import RobotResourceBase


class PageSendDocusignDocument(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pSendDocusignDocument = "xpath=//h1//span[contains(text(),'Send Docusign Document')]"
        self._variables["loc_text_header_pSendDocusignDocument"] = self.__loc_text_header_pSendDocusignDocument
        self.__loc_btn_sendWithDecusign_pSendDocusignDocument = "xpath=//div[@class='btn-holder']//input[@value='Send with Docusign']"
        self._variables["loc_btn_sendWithDecusign_pSendDocusignDocument"] = self.__loc_btn_sendWithDecusign_pSendDocusignDocument
        self.__locTemplate_text_quoteInfo_pSendDocusignDocument = "xpath=//*[@id=\"quoteinfo\"]/p[./*[contains(text(),'__NAME__')]]   # Replace __NAME__ with field name."
        self._variables["locTemplate_text_quoteInfo_pSendDocusignDocument"] = self.__locTemplate_text_quoteInfo_pSendDocusignDocument
        self.__loc_iframe_frame_pSendDocusignDocument = "xpath=//iframe[contains(@title,'accessibility title') and @scrolling='yes']"
        self._variables["loc_iframe_frame_pSendDocusignDocument"] = self.__loc_iframe_frame_pSendDocusignDocument

    def verify_send_docusign_document_page_loaded(self):
        '''Verify Send Docusign Document Page Loaded - MIGRATED\nVerified send docusign document page has loaded.'''
        self._log_keyword_start("Verify Send Docusign Document Page Loaded")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pSendDocusignDocument}    ${WAIT}    The iframe is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pSendDocusignDocument}", "${WAIT}", "The iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pSendDocusignDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pSendDocusignDocument}")
        self._log_step("Wait Until Element Is Visible     ${loc_text_header_pSendDocusignDocument}    ${WAIT}    The send docusign document page is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pSendDocusignDocument}", "${WAIT}", "The send docusign document page is not displayed.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_send_with_decusign_button_on_docusign_document_page(self):
        '''Click Send With Decusign Button On Docusign Document Page - MIGRATED\nClick send with decusign button on docusign document page.'''
        self._log_keyword_start("Click Send With Decusign Button On Docusign Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pSendDocusignDocument}    ${WAIT}    The iframe is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pSendDocusignDocument}", "${WAIT}", "The iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pSendDocusignDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pSendDocusignDocument}")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_sendWithDecusign_pSendDocusignDocument}    ${WAIT}    The send docusign document button is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_sendWithDecusign_pSendDocusignDocument}", "${WAIT}", "The send docusign document button is not displayed.")
        self._log_step("Scroll To Element    ${loc_btn_sendWithDecusign_pSendDocusignDocument}")
        self.run_step("Scroll To Element", "${loc_btn_sendWithDecusign_pSendDocusignDocument}")
        self._log_step("Click Element    ${loc_btn_sendWithDecusign_pSendDocusignDocument}")
        self.run_step("Click Element", "${loc_btn_sendWithDecusign_pSendDocusignDocument}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_quote_info_field_value_by_name_in_send_docusign_document_page(self, txt= None):
        '''Get Quote Info Field Value By Name In Send Docusign Document Page - MIGRATED\nGet the text value with given in Send Docusign Document page.\n*Argument:*\n- ${txt} - Text of field name.\n*Returns:*\n- ${fieldValue} - Text of field value.'''
        self._log_keyword_start("Get Quote Info Field Value By Name In Send Docusign Document Page")
        self.set_var("txt", txt)
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${loc_iframe_frame_pSendDocusignDocument}    ${WAIT}    The document view iframe is not displayed.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_iframe_frame_pSendDocusignDocument}", "${WAIT}", "The document view iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pSendDocusignDocument}")
        self.run_step("Select Frame", "${loc_iframe_frame_pSendDocusignDocument}")
        self._log_step("${txt_quoteInfo_pSendDocusignDocument}    Replace String    ${locTemplate_text_quoteInfo_pSendDocusignDocument}    __NAME__    ${txt}")
        _result = self.run_step("Replace String", "${locTemplate_text_quoteInfo_pSendDocusignDocument}", "__NAME__", "${txt}")
        self.set_var("txt_quoteInfo_pSendDocusignDocument", _result)
        self._log_step("Run Keyword And Continue On Failure    Wait Until Element Is Visible    ${txt_quoteInfo_pSendDocusignDocument}    ${WAIT}    The text field '${txt}' is not loaded on page.")
        self.run_step("Run Keyword And Continue On Failure", "Wait Until Element Is Visible", "${txt_quoteInfo_pSendDocusignDocument}", "${WAIT}", "The text field '${txt}' is not loaded on page.")
        self._log_step("${txt_value}    Get Text    ${txt_quoteInfo_pSendDocusignDocument}")
        _result = self.run_step("Get Text", "${txt_quoteInfo_pSendDocusignDocument}")
        self.set_var("txt_value", _result)
        self._log_step("${value}    Split String    ${txt_value}    :${SPACE}")
        _result = self.run_step("Split String", "${txt_value}", ":${SPACE}")
        self.set_var("value", _result)
        self._log_step("${fieldValue}    Set Variable    ${value}[1]")
        _result = self.run_step("Set Variable", "${value}[1]")
        self.set_var("fieldValue", _result)
        self._log_step("${fieldValue}    Remove String    ${fieldValue}    \"")
        _result = self.run_step("Remove String", "${fieldValue}", "\"")
        self.set_var("fieldValue", _result)
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        self._log_step("Return From Keyword    ${fieldValue}")
        self.run_step("Return From Keyword", "${fieldValue}")
        return None
