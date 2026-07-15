from library.robot_resource_base import RobotResourceBase


class PageReviewDocusignDocument(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_reviewAndDocusignDoc_pReviewDocusignDocument = "css=div#envelope"
        self._variables["loc_block_reviewAndDocusignDoc_pReviewDocusignDocument"] = self.__loc_block_reviewAndDocusignDoc_pReviewDocusignDocument
        self.__loc_label_agreeToUseDocusign_pReviewDocusignDocument = "css=[for='disclosureAccepted']"
        self._variables["loc_label_agreeToUseDocusign_pReviewDocusignDocument"] = self.__loc_label_agreeToUseDocusign_pReviewDocusignDocument
        self.__loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument = "css=[data-qa=\"ersd-agree-checkbox-label\"]"
        self._variables["loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument"] = self.__loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument
        self.__loc_block_documentSection_pReviewDocusignDocument = "css=section.documents"
        self._variables["loc_block_documentSection_pReviewDocusignDocument"] = self.__loc_block_documentSection_pReviewDocusignDocument
        self.__locTemplate_btn_actionBar_pReviewDocusignDocument = "xpath=//*[text()='__BTN__']  # Replace __BTN__ with header button name, eg, continue or finish."
        self._variables["locTemplate_btn_actionBar_pReviewDocusignDocument"] = self.__locTemplate_btn_actionBar_pReviewDocusignDocument
        self.__loc_btn_sign_pReviewDocusignDocument = "css=div.signature-tab-content"
        self._variables["loc_btn_sign_pReviewDocusignDocument"] = self.__loc_btn_sign_pReviewDocusignDocument
        self.__locTemplate_input_paymentInfomation_pReviewDocusignDocument = "xpath=//div[contains(@class,'text-tab') and contains(.,'__FIELD__')]//input  # Replace __FIELD__ with field name."
        self._variables["locTemplate_input_paymentInfomation_pReviewDocusignDocument"] = self.__locTemplate_input_paymentInfomation_pReviewDocusignDocument
        self.__loc_checkbox_storePaymentOption_pReviewDocusignDocument = "xpath=//div[contains(@class,'checkbox-tab') and contains(.,'Optional - AutoPay')]"
        self._variables["loc_checkbox_storePaymentOption_pReviewDocusignDocument"] = self.__loc_checkbox_storePaymentOption_pReviewDocusignDocument
        self.__loc_text_popUpHeader_pReviewDocusignDocument = "css=h1.dialog-title"
        self._variables["loc_text_popUpHeader_pReviewDocusignDocument"] = self.__loc_text_popUpHeader_pReviewDocusignDocument
        self.__loc_text_popUpHeader_forLegal_pReviewDocusignDocument = "css=[data-qa=\"adopt-dialog-title-heading\"]"
        self._variables["loc_text_popUpHeader_forLegal_pReviewDocusignDocument"] = self.__loc_text_popUpHeader_forLegal_pReviewDocusignDocument
        self.__loc_text_popUpHeaderNewModal_pReviewDocusignDocument = "xpath=//span[contains(@*, 'dialog-title')]"
        self._variables["loc_text_popUpHeaderNewModal_pReviewDocusignDocument"] = self.__loc_text_popUpHeaderNewModal_pReviewDocusignDocument
        self.__locTemplate_btn_buttonInModal_pReviewDocusignDocument = "xpath=//div[contains(@class,'footer')]/button[text()='__BUTTON__']  # Replace __BUTTON__ with footer button name, eg, Adapt New"
        self._variables["locTemplate_btn_buttonInModal_pReviewDocusignDocument"] = self.__locTemplate_btn_buttonInModal_pReviewDocusignDocument
        self.__locTemplate_btn_buttonInAdoptYourSignatureModal_pReviewDocusignDocument = "xpath=//button[contains(@class,'transform')]/span[text()='__BUTTON__']  # Replace __BUTTON__ with footer button name, eg, Adapt and sign."
        self._variables["locTemplate_btn_buttonInAdoptYourSignatureModal_pReviewDocusignDocument"] = self.__locTemplate_btn_buttonInAdoptYourSignatureModal_pReviewDocusignDocument
        self.__loc_block_paymentPopup_pReviewDocusignDocument = "xpath=//div[@id='advPay_header' and contains(.,'Payment')]"
        self._variables["loc_block_paymentPopup_pReviewDocusignDocument"] = self.__loc_block_paymentPopup_pReviewDocusignDocument
        self.__loc_text_paymentMethod_pReviewDocusignDocument = "xpath=//div[@class='btn-row']//button[contains(@class,'advPay_paymentMethodTile')]"
        self._variables["loc_text_paymentMethod_pReviewDocusignDocument"] = self.__loc_text_paymentMethod_pReviewDocusignDocument
        self.__locTemplate_btn_paymentMethod_pReviewDocusignDocument = "css=.btn-row button[data-qa*='__PAYMENT__']  # Replace __PAYMENT__ with the payment method."
        self._variables["locTemplate_btn_paymentMethod_pReviewDocusignDocument"] = self.__locTemplate_btn_paymentMethod_pReviewDocusignDocument
        self.__locTemplate_input_paymentField_pReviewDocusignDocument = "css=input#advPay___FIELD__    # Replace__FIELD__ with field id, eg, FirstName, LastName and etc."
        self._variables["locTemplate_input_paymentField_pReviewDocusignDocument"] = self.__locTemplate_input_paymentField_pReviewDocusignDocument
        self.__locTemplate_dropdown_paymentField_pReviewDocusignDocument = "css=select#advPay___FIELD__    # Replace__FIELD__ with field id, eg, cardCountry, cardState and etc."
        self._variables["locTemplate_dropdown_paymentField_pReviewDocusignDocument"] = self.__locTemplate_dropdown_paymentField_pReviewDocusignDocument
        self.__loc_block_editCardInfo_pReviewDocusignDocument = "xpath=//div[@id='payment-state-root' and .//a[contains(.,'EDIT CARD INFORMATION')]]"
        self._variables["loc_block_editCardInfo_pReviewDocusignDocument"] = self.__loc_block_editCardInfo_pReviewDocusignDocument
        self.__loc_text_paymentComplete_pReviewDocusignDocument = "xpath=//div[@class='advPay_processingLoader__statusText' and contains(.,'The document and payment has been completed')]"
        self._variables["loc_text_paymentComplete_pReviewDocusignDocument"] = self.__loc_text_paymentComplete_pReviewDocusignDocument
        self.__loc_text_postSigningHeader_pReviewDocusignDocument = "css=h1#yourDoneH1 , h1.ps-headline"
        self._variables["loc_text_postSigningHeader_pReviewDocusignDocument"] = self.__loc_text_postSigningHeader_pReviewDocusignDocument
        self.__locTemplate_btn_loginForm_pReviewDocusignDocument = "xpath=//form[@id='login-form']//button[text()='__BTN__']  # Replace __BTN__ with button name in login form"
        self._variables["locTemplate_btn_loginForm_pReviewDocusignDocument"] = self.__locTemplate_btn_loginForm_pReviewDocusignDocument
        self.__loc_btn_otherAction_pReviewDocusignDocument = "xpath=//button[@id='otherActionsButton']"
        self._variables["loc_btn_otherAction_pReviewDocusignDocument"] = self.__loc_btn_otherAction_pReviewDocusignDocument
        self.__loc_block_otherActionMenu_pReviewDocusignDocument = "xpath=//div[@id='otherActionsMenu']"
        self._variables["loc_block_otherActionMenu_pReviewDocusignDocument"] = self.__loc_block_otherActionMenu_pReviewDocusignDocument
        self.__locTemplate_btn_otherActionMenuItem_pReviewDocusignDocument = "xpath=//div[@id='otherActionsMenu']//button[text() = '__NAME__']    # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_otherActionMenuItem_pReviewDocusignDocument"] = self.__locTemplate_btn_otherActionMenuItem_pReviewDocusignDocument
        self.__locTemplate_text_declinePopHeader_pReviewDocusignDocument = "xpath=//h1[contains(.,'__NAME__')]"
        self._variables["locTemplate_text_declinePopHeader_pReviewDocusignDocument"] = self.__locTemplate_text_declinePopHeader_pReviewDocusignDocument
        self.__loc_btn_continueToDecline_pReviewDocusignDocument = "xpath=//button[.//span[.=\"Continue\"]]"
        self._variables["loc_btn_continueToDecline_pReviewDocusignDocument"] = self.__loc_btn_continueToDecline_pReviewDocusignDocument
        self.__loc_block_declineReasonTextBox_pReviewDocusignDocument = "xpath=//div[@id=\"decline-to-sign-content\"]//textarea"
        self._variables["loc_block_declineReasonTextBox_pReviewDocusignDocument"] = self.__loc_block_declineReasonTextBox_pReviewDocusignDocument
        self.__loc_btn_declineToSign_pReviewDocusignDocument = "xpath=//div[@id=\"decline-to-sign-modal-content\"]//div[@class=\"footer\"]//button[@type=\"submit\"]"
        self._variables["loc_btn_declineToSign_pReviewDocusignDocument"] = self.__loc_btn_declineToSign_pReviewDocusignDocument
        self.__loc_btn_retry_pReviewDocusignDocument = "xpath=//a[text()='Retry']"
        self._variables["loc_btn_retry_pReviewDocusignDocument"] = self.__loc_btn_retry_pReviewDocusignDocument

    def verify_review_docusign_document_page_loaded(self):
        '''Verify Review Docusign Document Page Loaded - MIGRATED\nVerify the Docusign document page loaded or not.'''
        self._log_keyword_start("Verify Review Docusign Document Page Loaded")
        self._log_step("${bool1}    Run Keyword And Return Status    Location Should Contain    docusign.net    The url don't contains docusign.net.")
        _result = self.run_step("Run Keyword And Return Status", "Location Should Contain", "docusign.net", "The url don't contains docusign.net.")
        self.set_var("bool1", _result)
        self._log_step("${bool2}    Run Keyword And Return Status    Wait Until Keyword Succeeds    2m    2s     Wait Until Page Contains Element    ${loc_block_reviewAndDocusignDoc_pReviewDocusignDocument}    ${WAIT}    The Docusign document page is not loaded.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Page Contains Element", "${loc_block_reviewAndDocusignDoc_pReviewDocusignDocument}", "${WAIT}", "The Docusign document page is not loaded.")
        self.set_var("bool2", _result)
        self._log_step("Return From Keyword If    ${bool1} or ${bool2}")
        self.run_step("Return From Keyword If", "${bool1} or ${bool2}")
        return None

    def click_retry_button_on_review_docusign_document_page(self):
        '''Click Retry Button On Review Docusign Document Page - MIGRATED\nClicks the retry button when the Docusign document page loading failed.'''
        self._log_keyword_start("Click Retry Button On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_retry_pReviewDocusignDocument}    ${WAIT}    The Retry button is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_retry_pReviewDocusignDocument}", "${WAIT}", "The Retry button is not displayed.")
        self._log_step("Click Element    ${loc_btn_retry_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_btn_retry_pReviewDocusignDocument}")
        return None

    def is_document_section_unlock_on_review_docusign_document_page(self):
        '''Is Document Section Unlock On Review Docusign Document Page - MIGRATED\nReturns a boolean indicating whether the document is locked or not.\n*Returns:*\n- ${isUnlock} - (Boolean) True if the document is unlock. False otherwise.'''
        self._log_keyword_start("Is Document Section Unlock On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_documentSection_pReviewDocusignDocument}    ${WAIT}    The document sectin is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_documentSection_pReviewDocusignDocument}", "${WAIT}", "The document sectin is not displayed.")
        self._log_step("${hidden}    Get Element Attribute    ${loc_block_documentSection_pReviewDocusignDocument}   aria-hidden")
        _result = self.run_step("Get Element Attribute", "${loc_block_documentSection_pReviewDocusignDocument}", "aria-hidden")
        self.set_var("hidden", _result)
        self._log_step("${isUnlock}    Set Variable If    '${hidden}'=='true'    ${False}    ${True}")
        _result = self.run_step("Set Variable If", "'${hidden}'=='true'", "${False}", "${True}")
        self.set_var("isUnlock", _result)
        self._log_step("Return From Keyword    ${isUnlock}")
        self.run_step("Return From Keyword", "${isUnlock}")
        return None

    def select_agree_to_use_docusign_checkbox_on_review_docusign_document_page(self):
        '''Select Agree To Use Docusign Checkbox On Review Docusign Document Page - MIGRATED\nSelect the "I agree to use electronic records and signatures" checkbox on Review Docusign Document page.'''
        self._log_keyword_start("Select Agree To Use Docusign Checkbox On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_label_agreeToUseDocusign_pReviewDocusignDocument}    ${WAIT}    The \"I agree to use electronic records and signatures\" label is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_label_agreeToUseDocusign_pReviewDocusignDocument}", "${WAIT}", "The \"I agree to use electronic records and signatures\" label is not visible.")
        self._log_step("Click Element    ${loc_label_agreeToUseDocusign_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_label_agreeToUseDocusign_pReviewDocusignDocument}")
        return None

    def select_agree_to_use_docusign_checkbox_for_legal_on_review_docusign_document_page(self):
        '''Select Agree To Use Docusign Checkbox For Legal On Review Docusign Document Page - MIGRATED\nSelect the "I agree to use electronic records and signatures" checkbox on Review Docusign Document page.'''
        self._log_keyword_start("Select Agree To Use Docusign Checkbox For Legal On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument}    ${WAIT}    The \"I agree to use electronic records and signatures\" label is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument}", "${WAIT}", "The \"I agree to use electronic records and signatures\" label is not visible.")
        self._log_step("Click Element    ${loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_label_legalDocAgreeToUseDocusign_pReviewDocusignDocument}")
        return None

    def click_action_bar_button_by_name_on_review_docusign_document_page(self, txt_button= None):
        '''Click Action Bar Button By Name On Review Docusign Document Page - MIGRATED\nClicks on the button in action bar by name on Decosign page.\n*Argument(s):*\n- ${txt_button} - The name of action bar button.'''
        self._log_keyword_start("Click Action Bar Button By Name On Review Docusign Document Page")
        self.set_var("txt_button", txt_button)
        self._log_step("${loc_btn_actionBar}    Replace String    ${locTemplate_btn_actionBar_pReviewDocusignDocument}    __BTN__    ${txt_button.capitalize()}")
        _result = self.run_step("Replace String", "${locTemplate_btn_actionBar_pReviewDocusignDocument}", "__BTN__", "${txt_button.capitalize()}")
        self.set_var("loc_btn_actionBar", _result)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible    ${loc_btn_actionBar}    ${WAIT}    The '${txt_button}' button is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${loc_btn_actionBar}", "${WAIT}", "The '${txt_button}' button is not visible on Review Docusign Document page.")
        self._log_step("Scroll To Element    ${loc_btn_actionBar}")
        self.run_step("Scroll To Element", "${loc_btn_actionBar}")
        self._log_step("Click Element Using Javascript   ${loc_btn_actionBar}")
        self.run_step("Click Element Using Javascript", "${loc_btn_actionBar}")
        return None

    def click_sign_button_on_review_docusign_document_page(self):
        '''Click Sign Button On Review Docusign Document Page - MIGRATED\nClicks the Sign page on Review Docusign Document page.'''
        self._log_keyword_start("Click Sign Button On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_sign_pReviewDocusignDocument}    ${WAIT}    The Sign button is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_sign_pReviewDocusignDocument}", "${WAIT}", "The Sign button is not visible on Review Docusign Document page.")
        self._log_step("Click Element    ${loc_btn_sign_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_btn_sign_pReviewDocusignDocument}")
        return None

    def input_text_into_bank_information_field_on_review_docusign_document_page(self, txt_field= None, text= None):
        '''Input Text Into Bank Information Field On Review Docusign Document Page - MIGRATED\nInput the text into given field on Review Docusign DOcuemnt page.\n*Argument(s):*\n- ${txt_field} - The field of bank information.\n- ${text} - The text to be entered.'''
        self._log_keyword_start("Input Text Into Bank Information Field On Review Docusign Document Page")
        self.set_var("txt_field", txt_field)
        self.set_var("text", text)
        self._log_step("${loc_input_paymentInfomation}    Replace String    ${locTemplate_input_paymentInfomation_pReviewDocusignDocument}    __FIELD__    ${txt_field}")
        _result = self.run_step("Replace String", "${locTemplate_input_paymentInfomation_pReviewDocusignDocument}", "__FIELD__", "${txt_field}")
        self.set_var("loc_input_paymentInfomation", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_input_paymentInfomation}    ${WAIT}    The '${txt_field}' is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_paymentInfomation}", "${WAIT}", "The '${txt_field}' is not visible on Review Docusign Document page.")
        self._log_step("Input Text    ${loc_input_paymentInfomation}    ${text}")
        self.run_step("Input Text", "${loc_input_paymentInfomation}", "${text}")
        return None

    def is_store_payment_option_checked_on_review_docusign_document_page(self):
        '''Is Store Payment Option Checked On Review Docusign Document Page - MIGRATED\nReturns a boolean indicatin whether the store payment information option is checked or not.\n*Returns:*\n- ${isChecked} - （Boolean) True if the store payment information option is checked. False otherwise.'''
        self._log_keyword_start("Is Store Payment Option Checked On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_checkbox_storePaymentOption_pReviewDocusignDocument}    ${WAIT}    The option Store payment information is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_checkbox_storePaymentOption_pReviewDocusignDocument}", "${WAIT}", "The option Store payment information is not visible on Review Docusign Document page.")
        self._log_step("${class}    Get Element Attribute    ${loc_checkbox_storePaymentOption_pReviewDocusignDocument}    class")
        _result = self.run_step("Get Element Attribute", "${loc_checkbox_storePaymentOption_pReviewDocusignDocument}", "class")
        self.set_var("class", _result)
        self._log_step("${isChecked}    Run Keyword And Return Status    Should Not Contain    ${class}    active-tab")
        _result = self.run_step("Run Keyword And Return Status", "Should Not Contain", "${class}", "active-tab")
        self.set_var("isChecked", _result)
        self._log_step("Return From Keyword    ${isChecked}")
        self.run_step("Return From Keyword", "${isChecked}")
        self._log_step("## Adopt Your Signature Window")
        return None

    def get_popup_header_on_review_docusign_document_page(self):
        '''Get Popup Header On Review Docusign Document Page - MIGRATED\nReturns the text of header in the Docusign popup on Review Docusign Document page.\n*Returns:*\n- ${header} - Text of header in the Docusign popup.'''
        self._log_keyword_start("Get Popup Header On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_popUpHeader_pReviewDocusignDocument}    ${WAIT}    The header in Docusign popup is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_popUpHeader_pReviewDocusignDocument}", "${WAIT}", "The header in Docusign popup is not visible on Review Docusign Document page.")
        self._log_step("${header}    Get Text    ${loc_text_popUpHeader_pReviewDocusignDocument}")
        _result = self.run_step("Get Text", "${loc_text_popUpHeader_pReviewDocusignDocument}")
        self.set_var("header", _result)
        self._log_step("Return From Keyword    ${header}")
        self.run_step("Return From Keyword", "${header}")
        return None

    def get_popup_header_for_legal_on_review_docusign_document_page(self):
        '''Get Popup Header For Legal On Review Docusign Document Page - MIGRATED\nReturns the text of header in the Docusign popup on Review Docusign Document page.\n*Returns:*\n- ${header} - Text of header in the Docusign popup.'''
        self._log_keyword_start("Get Popup Header For Legal On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_popUpHeader_forLegal_pReviewDocusignDocument}    ${WAIT}    The header in Docusign popup is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_popUpHeader_forLegal_pReviewDocusignDocument}", "${WAIT}", "The header in Docusign popup is not visible on Review Docusign Document page.")
        self._log_step("${header}    Get Text    ${loc_text_popUpHeader_forLegal_pReviewDocusignDocument}")
        _result = self.run_step("Get Text", "${loc_text_popUpHeader_forLegal_pReviewDocusignDocument}")
        self.set_var("header", _result)
        self._log_step("Return From Keyword    ${header}")
        self.run_step("Return From Keyword", "${header}")
        return None

    def get_popup_header_of_new_modal_on_review_docusign_document_page(self):
        '''Get Popup Header Of New Modal On Review Docusign Document Page - MIGRATED\nReturns the text of header of the new modal in the Docusign popup on Review Docusign Document page.\n*Returns:*\n- ${header} - Text of header in the Docusign popup.'''
        self._log_keyword_start("Get Popup Header Of New Modal On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_popUpHeaderNewModal_pReviewDocusignDocument}    ${WAIT}    The header of the new modal in Docusign popup is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_popUpHeaderNewModal_pReviewDocusignDocument}", "${WAIT}", "The header of the new modal in Docusign popup is not visible on Review Docusign Document page.")
        self._log_step("${header}    Get Text    ${loc_text_popUpHeaderNewModal_pReviewDocusignDocument}")
        _result = self.run_step("Get Text", "${loc_text_popUpHeaderNewModal_pReviewDocusignDocument}")
        self.set_var("header", _result)
        self._log_step("Return From Keyword    ${header}")
        self.run_step("Return From Keyword", "${header}")
        return None

    def click_specific_footer_button_in_signature_modal_on_review_docusign_document_page(self, button= None):
        '''Click Specific Footer Button In Signature Modal On Review Docusign Document Page - MIGRATED\nClicks on the button according to the given button name in the Signature modal.\n*Argument(s):*\n- ${button} - The name of footer button.'''
        self._log_keyword_start("Click Specific Footer Button In Signature Modal On Review Docusign Document Page")
        self.set_var("button", button)
        self._log_step("${loc_btn_buttonInModal}    Replace String    ${locTemplate_btn_buttonInModal_pReviewDocusignDocument}    __BUTTON__    ${button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_buttonInModal_pReviewDocusignDocument}", "__BUTTON__", "${button}")
        self.set_var("loc_btn_buttonInModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_btn_buttonInModal}    ${WAIT}    The '${button}' button is not visible in the Signature modal on Review Docusign Document page.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_btn_buttonInModal}", "${WAIT}", "The '${button}' button is not visible in the Signature modal on Review Docusign Document page.")
        self._log_step("Click Element Using Javascript  ${loc_btn_buttonInModal}")
        self.run_step("Click Element Using Javascript", "${loc_btn_buttonInModal}")
        return None

    def click_specific_footer_button_in_adopt_your_signature_modal_on_review_docusign_document_page(self, button= None):
        '''Click Specific Footer Button In Adopt Your Signature Modal On Review Docusign Document Page - MIGRATED\nClicks on the button according to the given button name in the Adopt Your Signature modal.\n*Argument(s):*\n- ${button} - The name of footer button.'''
        self._log_keyword_start("Click Specific Footer Button In Adopt Your Signature Modal On Review Docusign Document Page")
        self.set_var("button", button)
        self._log_step("${loc_btn_buttonInModal}    Replace String    ${locTemplate_btn_buttonInAdoptYourSignatureModal_pReviewDocusignDocument}    __BUTTON__    ${button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_buttonInAdoptYourSignatureModal_pReviewDocusignDocument}", "__BUTTON__", "${button}")
        self.set_var("loc_btn_buttonInModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_btn_buttonInModal}    ${WAIT}    The '${button}' button is not visible in the Adopt Your Signature modal on Review Docusign Document page.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_btn_buttonInModal}", "${WAIT}", "The '${button}' button is not visible in the Adopt Your Signature modal on Review Docusign Document page.")
        self._log_step("Click Element Using Javascript  ${loc_btn_buttonInModal}")
        self.run_step("Click Element Using Javascript", "${loc_btn_buttonInModal}")
        self._log_step("## Payment popup")
        return None

    def confirm_payment_popup_displayed_on_review_docusign_document_page(self):
        '''Confirm Payment Popup Displayed On Review Docusign Document Page - MIGRATED\nVerify whether the Payment popup is displayed or not.'''
        self._log_keyword_start("Confirm Payment Popup Displayed On Review Docusign Document Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_block_paymentPopup_pReviewDocusignDocument}    ${WAIT}    The Payment popup is not displayed.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_block_paymentPopup_pReviewDocusignDocument}", "${WAIT}", "The Payment popup is not displayed.")
        return None

    def get_list_of_payment_method_on_review_docusign_document_page(self):
        '''Get List Of Payment Method On Review Docusign Document Page - MIGRATED\nReturns the list of payment methods on Review Docusign Document page.\n*Returns:*\n- ${paymentMethodList} - The list of payment method.'''
        self._log_keyword_start("Get List Of Payment Method On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_paymentMethod_pReviewDocusignDocument}    ${WAIT}    The payment method button is not visible in the payment popup on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_paymentMethod_pReviewDocusignDocument}", "${WAIT}", "The payment method button is not visible in the payment popup on Review Docusign Document page.")
        self._log_step("${count}    Get Element Count    ${loc_text_paymentMethod_pReviewDocusignDocument}")
        _result = self.run_step("Get Element Count", "${loc_text_paymentMethod_pReviewDocusignDocument}")
        self.set_var("count", _result)
        self._log_step("${paymentMethodList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("paymentMethodList", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_paymentMethod}    Get Text    ${loc_text_paymentMethod_pReviewDocusignDocument}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_text_paymentMethod_pReviewDocusignDocument}\\[${index}]")
        self.set_var("txt_paymentMethod", _result)
        self._log_step("Append To List    ${paymentMethodList}    ${txt_paymentMethod}")
        self.run_step("Append To List", "${paymentMethodList}", "${txt_paymentMethod}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${paymentMethodList}")
        self.run_step("Return From Keyword", "${paymentMethodList}")
        return None

    def click_payment_method_button_by_name_on_review_docusign_document_page(self, paymentmethod= None):
        '''Click Payment Method Button By Name On Review Docusign Document Page - MIGRATED\nClicks on the given payment method in payment popup on Decusign page.\n*Argument(s):*\n- ${paymentMethod} - The name of payment method, eg, creditcard or bankaccount.'''
        self._log_keyword_start("Click Payment Method Button By Name On Review Docusign Document Page")
        self.set_var("paymentmethod", paymentmethod)
        self._log_step("${loc_btn_paymentMethod}    Replace String    ${locTemplate_btn_paymentMethod_pReviewDocusignDocument}    __PAYMENT__    ${paymentMethod}")
        _result = self.run_step("Replace String", "${locTemplate_btn_paymentMethod_pReviewDocusignDocument}", "__PAYMENT__", "${paymentMethod}")
        self.set_var("loc_btn_paymentMethod", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_paymentMethod}    ${WAIT}    The '${paymentMethod}' payment method button is not visible in the payment popup on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_paymentMethod}", "${WAIT}", "The '${paymentMethod}' payment method button is not visible in the payment popup on Review Docusign Document page.")
        self._log_step("Click Element Using Javascript    ${loc_btn_paymentMethod}")
        self.run_step("Click Element Using Javascript", "${loc_btn_paymentMethod}")
        return None

    def input_into_payment_field_by_name_on_review_docusign_document_page(self, field= None, value= None):
        '''Input Into Payment Field By Name On Review Docusign Document Page - MIGRATED\nInput given value into specific field on Review Docusign Document page.\n*Argument(s):*\n- ${field} - The id of payment field, eg, FirstName, CardNumber and so on.\n- ${value} - The value to be entered.'''
        self._log_keyword_start("Input Into Payment Field By Name On Review Docusign Document Page")
        self.set_var("field", field)
        self.set_var("value", value)
        self._log_step("${loc_input_paymentField}    Replace String    ${locTemplate_input_paymentField_pReviewDocusignDocument}    __FIELD__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_input_paymentField_pReviewDocusignDocument}", "__FIELD__", "${field}")
        self.set_var("loc_input_paymentField", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_input_paymentField}    ${WAIT}    The '${field}' field is not visible in the payment popup on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_paymentField}", "${WAIT}", "The '${field}' field is not visible in the payment popup on Review Docusign Document page.")
        self._log_step("Input Text    ${loc_input_paymentField}    ${value}")
        self.run_step("Input Text", "${loc_input_paymentField}", "${value}")
        return None

    def select_option_for_specific_payment_field_on_review_docusign_document_page(self, field= None, option= None):
        '''Select Option For Specific Payment Field On Review Docusign Document Page - MIGRATED\nSelect given option for specific dropdown field on Review Docusign Document page.\n*Argument(s):*\n- ${field} - The id of payment dropdown field, eg, cardCountry, cardState.\n- ${option} - The value to be selected.'''
        self._log_keyword_start("Select Option For Specific Payment Field On Review Docusign Document Page")
        self.set_var("field", field)
        self.set_var("option", option)
        self._log_step("${loc_dropdown_paymentField}    Replace String    ${locTemplate_dropdown_paymentField_pReviewDocusignDocument}    __FIELD__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_paymentField_pReviewDocusignDocument}", "__FIELD__", "${field}")
        self.set_var("loc_dropdown_paymentField", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_paymentField}    ${WAIT}    The '${field}' field is not visible in the payment popup on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_paymentField}", "${WAIT}", "The '${field}' field is not visible in the payment popup on Review Docusign Document page.")
        self._log_step("Select From List By Label    ${loc_dropdown_paymentField}    ${option}")
        self.run_step("Select From List By Label", "${loc_dropdown_paymentField}", "${option}")
        return None

    def confirm_eidt_card_information_popup_displayed_on_review_docusign_document_page(self):
        '''Confirm Eidt Card Information Popup Displayed On Review Docusign Document Page - MIGRATED\nVerify whether the Eidt Card Information popup is displayed or not.'''
        self._log_keyword_start("Confirm Eidt Card Information Popup Displayed On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_editCardInfo_pReviewDocusignDocument}    ${WAIT}    The Eidt Card Information popup is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_editCardInfo_pReviewDocusignDocument}", "${WAIT}", "The Eidt Card Information popup is not displayed.")
        return None

    def confirm_payment_complete_message_is_displayed_on_review_docusign_document_page(self):
        '''Confirm Payment Complete Message Is Displayed On Review Docusign Document Page - MIGRATED\nVerify payment complete message is displayed or not on Review Docusign Document page.'''
        self._log_keyword_start("Confirm Payment Complete Message Is Displayed On Review Docusign Document Page")
        self._log_step("Wait Until Keyword Succeeds    2m    1s    Wait Until Element Is Visible    ${loc_text_paymentComplete_pReviewDocusignDocument}    ${WAIT}    The 'The document and payment has been completed' message is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Visible", "${loc_text_paymentComplete_pReviewDocusignDocument}", "${WAIT}", "The 'The document and payment has been completed' message is not visible.")
        self._log_step("## Finish Signning page")
        return None

    def get_header_of_finish_signing_on_review_docusign_document_page(self):
        '''Get Header Of Finish Signing On Review Docusign Document Page - MIGRATED\nReturns the text of header in finish signing page.\n*Returns:*\n- ${header} - Text of finish signing header.'''
        self._log_keyword_start("Get Header Of Finish Signing On Review Docusign Document Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_text_postSigningHeader_pReviewDocusignDocument}    ${WAIT}    The header in the finish signing page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_text_postSigningHeader_pReviewDocusignDocument}", "${WAIT}", "The header in the finish signing page is not visible.")
        self._log_step("${header}    Get Text    ${loc_text_postSigningHeader_pReviewDocusignDocument}")
        _result = self.run_step("Get Text", "${loc_text_postSigningHeader_pReviewDocusignDocument}")
        self.set_var("header", _result)
        self._log_step("Return From Keyword    ${header}")
        self.run_step("Return From Keyword", "${header}")
        return None

    def click_button_in_login_to_docusign_window_on_review_docusign_document_page(self, button= None):
        '''Click Button In Login To Docusign Window On Review Docusign Document Page - MIGRATED\nClick the specific button in Log in to Docusign window on Review Docusign Document page.\n*Argument(s):*\n- ${button} - The button name in Log in to Docusign window.'''
        self._log_keyword_start("Click Button In Login To Docusign Window On Review Docusign Document Page")
        self.set_var("button", button)
        self._log_step("${loc_btn_loginForm}    Replace String    ${locTemplate_btn_loginForm_pReviewDocusignDocument}    __BTN__    ${button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_loginForm_pReviewDocusignDocument}", "__BTN__", "${button}")
        self.set_var("loc_btn_loginForm", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_loginForm}    ${WAIT}    The '${button}' is not visible on Review Docusign Document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_loginForm}", "${WAIT}", "The '${button}' is not visible on Review Docusign Document page.")
        self._log_step("Click Element    ${loc_btn_loginForm}")
        self.run_step("Click Element", "${loc_btn_loginForm}")
        self._log_step("## Decline To Sign")
        return None

    def click_other_actions_dropdown_menu_on_review_docusign_document_page(self):
        '''Click Other Actions Dropdown Menu On Review Docusign Document Page - MIGRATED\nOpen other actions dropdown menu.'''
        self._log_keyword_start("Click Other Actions Dropdown Menu On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_otherAction_pReviewDocusignDocument}    ${WAIT}    The the other action button is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_otherAction_pReviewDocusignDocument}", "${WAIT}", "The the other action button is not displayed.")
        self._log_step("Click Element    ${loc_btn_otherAction_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_btn_otherAction_pReviewDocusignDocument}")
        return None

    def confirm_other_actions_dropdown_menu_is_displayed_on_review_docusign_document_page(self):
        '''Confirm Other Actions Dropdown Menu Is Displayed On Review Docusign Document Page - MIGRATED\nConfirm other actions dropdown menu is open.'''
        self._log_keyword_start("Confirm Other Actions Dropdown Menu Is Displayed On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_block_otherActionMenu_pReviewDocusignDocument}    ${WAIT}    The the other action menu is not open.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_otherActionMenu_pReviewDocusignDocument}", "${WAIT}", "The the other action menu is not open.")
        return None

    def click_other_actions_item_by_name_on_review_docusign_document_page(self, txt_name= None):
        '''Click Other Actions Item By Name On Review Docusign Document Page - MIGRATED\nclick other actions dropDown menu item.\n*Arguments:*\n- ${txt_name} - Text of menu item name.'''
        self._log_keyword_start("Click Other Actions Item By Name On Review Docusign Document Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_otherActionMenuItem_pDocusignDocumentPage}    Replace String    ${locTemplate_btn_otherActionMenuItem_pReviewDocusignDocument}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_otherActionMenuItem_pReviewDocusignDocument}", "__NAME__", "${txt_name}")
        self.set_var("btn_otherActionMenuItem_pDocusignDocumentPage", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_otherActionMenuItem_pDocusignDocumentPage}    ${WAIT}    The the menu item ${txt_name} is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${btn_otherActionMenuItem_pDocusignDocumentPage}", "${WAIT}", "The the menu item ${txt_name} is not displayed.")
        self._log_step("Click Element    ${btn_otherActionMenuItem_pDocusignDocumentPage}")
        self.run_step("Click Element", "${btn_otherActionMenuItem_pDocusignDocumentPage}")
        return None

    def confirm_sepcific_header_text_is_displayed_on_review_docusign_document_page(self, txt_name= None):
        '''Confirm Sepcific Header Text Is Displayed On Review Docusign Document Page - MIGRATED\nConfirm sepcific header text is displayed on review docusign document page.\n*Arguments:*\n- ${txt_name} - Text of menu item name.'''
        self._log_keyword_start("Confirm Sepcific Header Text Is Displayed On Review Docusign Document Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${text_declinePopHeader_pReviewDocusignDocument}    Replace String    ${locTemplate_text_declinePopHeader_pReviewDocusignDocument}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_declinePopHeader_pReviewDocusignDocument}", "__NAME__", "${txt_name}")
        self.set_var("text_declinePopHeader_pReviewDocusignDocument", _result)
        self._log_step("Wait Until Element Is Visible     ${text_declinePopHeader_pReviewDocusignDocument}    ${WAIT}    The ${txt_name} text is displayed on review docusign document page.")
        self.run_step("Wait Until Element Is Visible", "${text_declinePopHeader_pReviewDocusignDocument}", "${WAIT}", "The ${txt_name} text is displayed on review docusign document page.")
        return None

    def click_continue_to_decline_button_on_review_docusign_document_page(self):
        '''Click Continue To Decline Button On Review Docusign Document Page - MIGRATED\nClicks the continue to decline button on review docusign document page.'''
        self._log_keyword_start("Click Continue To Decline Button On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_continueToDecline_pReviewDocusignDocument}    ${WAIT}    The the continue button to decline is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_continueToDecline_pReviewDocusignDocument}", "${WAIT}", "The the continue button to decline is not displayed.")
        self._log_step("Click Element    ${loc_btn_continueToDecline_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_btn_continueToDecline_pReviewDocusignDocument}")
        return None

    def confirm_decline_reason_text_box_is_displayed_on_review_docusign_document_page(self):
        '''Confirm Decline Reason Text Box Is Displayed On Review Docusign Document Page - MIGRATED\nConfirm decline reason text box is displayed on review docusign document page.'''
        self._log_keyword_start("Confirm Decline Reason Text Box Is Displayed On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_block_declineReasonTextBox_pReviewDocusignDocument}    ${WAIT}    The decline reason text box is not displayed on review docusign document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_declineReasonTextBox_pReviewDocusignDocument}", "${WAIT}", "The decline reason text box is not displayed on review docusign document page.")
        return None

    def input_decline_reason_on_review_docusign_document_page(self, value= None):
        '''Input Decline Reason On Review Docusign Document Page - MIGRATED\nInput decline reason on review docusign document page.\n*Arguments:*\n- ${value} - Value of decline reason.'''
        self._log_keyword_start("Input Decline Reason On Review Docusign Document Page")
        self.set_var("value", value)
        self._log_step("Wait Until Element Is Visible     ${loc_block_declineReasonTextBox_pReviewDocusignDocument}    ${WAIT}    The decline reason text box is not displayed on review docusign document page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_declineReasonTextBox_pReviewDocusignDocument}", "${WAIT}", "The decline reason text box is not displayed on review docusign document page.")
        self._log_step("Input Text    ${loc_block_declineReasonTextBox_pReviewDocusignDocument}    ${value}")
        self.run_step("Input Text", "${loc_block_declineReasonTextBox_pReviewDocusignDocument}", "${value}")
        return None

    def click_decline_to_sign_button_on_review_docusign_document_page(self):
        '''Click Decline To Sign Button On Review Docusign Document Page - MIGRATED\nClicks the decline to sign button on review docusign document page.'''
        self._log_keyword_start("Click Decline To Sign Button On Review Docusign Document Page")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_declineToSign_pReviewDocusignDocument}    ${WAIT}    The the decline to sign button is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_declineToSign_pReviewDocusignDocument}", "${WAIT}", "The the decline to sign button is not displayed.")
        self._log_step("Click Element    ${loc_btn_declineToSign_pReviewDocusignDocument}")
        self.run_step("Click Element", "${loc_btn_declineToSign_pReviewDocusignDocument}")
        return None

    def actions_on_documents_on_review_docusign_document_page(self, adopt= False):
        '''Actions On Documents On Review Docusign Document Page - MIGRATED\nActions on review docusign document.\n*Arguments:*\n- ${adopt} - (Boolean) True if the document is firstly to be signed. False otherwise.'''
        self._log_keyword_start("Actions On Documents On Review Docusign Document Page")
        self.set_var("adopt", adopt)
        self._log_step("${isLoaded}    Run Keyword And Return Status     Wait Until Keyword Succeeds    2m    2s    Verify Review Docusign Document Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Verify Review Docusign Document Page Loaded")
        self.set_var("isLoaded", _result)
        self._log_step("Run Keyword If    not ${isLoaded}    Run Keywords    Click Retry Button On Review Docusign Document Page    AND    Wait Until Keyword Succeeds    2m    2s    Verify Review Docusign Document Page Loaded")
        self.run_step("Run Keyword If", "not ${isLoaded}", "Run Keywords", "Click Retry Button On Review Docusign Document Page", "AND", "Wait Until Keyword Succeeds", "2m", "2s", "Verify Review Docusign Document Page Loaded")
        self._log_step("${status}    Run Keyword And Return Status    Wait Until Keyword Succeeds    2m    2s    Verify Review Docusign Document Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Verify Review Docusign Document Page Loaded")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}    Run Keywords    Reload Page    AND Wait Until Keyword Succeeds 2m 2s Verify Review Docusign Document Page Loaded")
        self.run_step("Run Keyword If", "not ${status}", "Run Keywords", "Reload Page", "AND Wait Until Keyword Succeeds 2m 2s Verify Review Docusign Document Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Switch Window    title=Review and sign document(s) | Docusign")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Switch Window", "title=Review and sign document(s) | Docusign")
        self._log_step("Run Keyword And Ignore Error     Select Agree To Use Docusign Checkbox On Review Docusign Document Page")
        self.run_step("Run Keyword And Ignore Error", "Select Agree To Use Docusign Checkbox On Review Docusign Document Page")
        self._log_step("Click Action Bar Button By Name On Review Docusign Document Page    continue")
        self.run_step("Click Action Bar Button By Name On Review Docusign Document Page", "continue")
        self._log_step("${isUnlock}    Is Document Section Unlock On Review Docusign Document Page")
        _result = self.run_step("Is Document Section Unlock On Review Docusign Document Page")
        self.set_var("isUnlock", _result)
        self._log_step("Should Be True    ${isUnlock}    The document is locked after clicking check the agree and continue button.")
        self.run_step("Should Be True", "${isUnlock}", "The document is locked after clicking check the agree and continue button.")
        self._log_step("Run Keyword And Continue On Failure    Click Sign Button On Review Docusign Document Page")
        self.run_step("Run Keyword And Continue On Failure", "Click Sign Button On Review Docusign Document Page")
        self._log_step("Sleep   3s")
        self.run_step("Sleep", "3s")
        self._log_step("Run Keyword And Continue On Failure    Adopt And Sign On Review Docusign Document Page    ${adopt}")
        self.run_step("Run Keyword And Continue On Failure", "Adopt And Sign On Review Docusign Document Page", "${adopt}")
        self._log_step("Click Action Bar Button By Name On Review Docusign Document Page    finish")
        self.run_step("Click Action Bar Button By Name On Review Docusign Document Page", "finish")
        self._log_step("Sleep   5s  #Wait popup display.")
        self.run_step("Sleep", "5s", "#Wait popup display.")
        self._log_step("${popupOpened}    Run Keyword And Return Status      Wait Until Keyword Succeeds    2m    2s     Confirm Payment Popup Displayed On Review Docusign Document Page")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Confirm Payment Popup Displayed On Review Docusign Document Page")
        self.set_var("popupOpened", _result)
        self._log_step("Run Keyword If    not ${popupOpened}    Run Keywords    Click Action Bar Button By Name On Review Docusign Document Page    finish    AND Wait Until Keyword Succeeds 2m 2s Confirm Payment Popup Displayed On Review Docusign Document Page")
        self.run_step("Run Keyword If", "not ${popupOpened}", "Run Keywords", "Click Action Bar Button By Name On Review Docusign Document Page", "finish", "AND Wait Until Keyword Succeeds 2m 2s Confirm Payment Popup Displayed On Review Docusign Document Page")
        return None

    def actions_on_documents_for_legal_on_review_docusign_document_page(self, adopt= False):
        '''Actions On Documents For Legal On Review Docusign Document Page - MIGRATED\nActions on review docusign document.\n*Arguments:*\n- ${adopt} - (Boolean) True if the document is firstly to be signed. False otherwise.'''
        self._log_keyword_start("Actions On Documents For Legal On Review Docusign Document Page")
        self.set_var("adopt", adopt)
        self._log_step("${isLoaded}    Run Keyword And Return Status     Wait Until Keyword Succeeds    2m    2s    Verify Review Docusign Document Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Verify Review Docusign Document Page Loaded")
        self.set_var("isLoaded", _result)
        self._log_step("Run Keyword If    not ${isLoaded}    Run Keywords    Click Retry Button On Review Docusign Document Page    AND    Wait Until Keyword Succeeds    2m    2s    Verify Review Docusign Document Page Loaded")
        self.run_step("Run Keyword If", "not ${isLoaded}", "Run Keywords", "Click Retry Button On Review Docusign Document Page", "AND", "Wait Until Keyword Succeeds", "2m", "2s", "Verify Review Docusign Document Page Loaded")
        self._log_step("${status}    Run Keyword And Return Status    Wait Until Keyword Succeeds    2m    2s    Verify Review Docusign Document Page Loaded")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Verify Review Docusign Document Page Loaded")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}    Run Keywords    Reload Page    AND Wait Until Keyword Succeeds 2m 2s Verify Review Docusign Document Page Loaded")
        self.run_step("Run Keyword If", "not ${status}", "Run Keywords", "Reload Page", "AND Wait Until Keyword Succeeds 2m 2s Verify Review Docusign Document Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Switch Window    title=Review and sign document(s) | Docusign")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Switch Window", "title=Review and sign document(s) | Docusign")
        self._log_step("Run Keyword And Ignore Error       Select Agree To Use Docusign Checkbox For Legal On Review Docusign Document Page")
        self.run_step("Run Keyword And Ignore Error", "Select Agree To Use Docusign Checkbox For Legal On Review Docusign Document Page")
        self._log_step("Click Action Bar Button By Name On Review Docusign Document Page    continue")
        self.run_step("Click Action Bar Button By Name On Review Docusign Document Page", "continue")
        self._log_step("${isUnlock}    Is Document Section Unlock On Review Docusign Document Page")
        _result = self.run_step("Is Document Section Unlock On Review Docusign Document Page")
        self.set_var("isUnlock", _result)
        self._log_step("Should Be True    ${isUnlock}    The document is locked after clicking check the agree and continue button.")
        self.run_step("Should Be True", "${isUnlock}", "The document is locked after clicking check the agree and continue button.")
        self._log_step("Run Keyword And Continue On Failure    Click Sign Button On Review Docusign Document Page")
        self.run_step("Run Keyword And Continue On Failure", "Click Sign Button On Review Docusign Document Page")
        self._log_step("Sleep   3s")
        self.run_step("Sleep", "3s")
        self._log_step("Run Keyword And Continue On Failure    Adopt And Sign For Legal On Review Docusign Document Page    ${adopt}")
        self.run_step("Run Keyword And Continue On Failure", "Adopt And Sign For Legal On Review Docusign Document Page", "${adopt}")
        self._log_step("Click Action Bar Button By Name On Review Docusign Document Page    finish")
        self.run_step("Click Action Bar Button By Name On Review Docusign Document Page", "finish")
        self._log_step("Sleep   5s  #Wait popup display.")
        self.run_step("Sleep", "5s", "#Wait popup display.")
        self._log_step("${popupOpened}    Run Keyword And Return Status      Wait Until Keyword Succeeds    2m    2s     Confirm Payment Popup Displayed On Review Docusign Document Page")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Confirm Payment Popup Displayed On Review Docusign Document Page")
        self.set_var("popupOpened", _result)
        self._log_step("Run Keyword If    not ${popupOpened}    Run Keywords    Click Action Bar Button By Name On Review Docusign Document Page    finish    AND Wait Until Keyword Succeeds 2m 2s Confirm Payment Popup Displayed On Review Docusign Document Page")
        self.run_step("Run Keyword If", "not ${popupOpened}", "Run Keywords", "Click Action Bar Button By Name On Review Docusign Document Page", "finish", "AND Wait Until Keyword Succeeds 2m 2s Confirm Payment Popup Displayed On Review Docusign Document Page")
        return None

    def adopt_and_sign_on_review_docusign_document_page(self, adopt= True):
        '''Adopt And Sign On Review Docusign Document Page - MIGRATED\nAdopt and sign on review docusign document page.\n*Arguments:*\n- ${adopt} - (Boolean) True if the document is firstly to be signed. False otherwise.'''
        self._log_keyword_start("Adopt And Sign On Review Docusign Document Page")
        self.set_var("adopt", adopt)
        self._log_step("Return From Keyword If    not ${adopt}")
        self.run_step("Return From Keyword If", "not ${adopt}")
        self._log_step("${header}       Get Popup Header On Review Docusign Document Page")
        _result = self.run_step("Get Popup Header On Review Docusign Document Page")
        self.set_var("header", _result)
        self._log_step("Should Be Equal    ${header}    My Signatures and Initials    The expected 'My Signatures and Initials' header is not displayed.")
        self.run_step("Should Be Equal", "${header}", "My Signatures and Initials", "The expected 'My Signatures and Initials' header is not displayed.")
        self._log_step("Click Specific Footer Button In Signature Modal On Review Docusign Document Page    Adopt New")
        self.run_step("Click Specific Footer Button In Signature Modal On Review Docusign Document Page", "Adopt New")
        self._log_step("Click Specific Footer Button In Adopt Your Signature Modal On Review Docusign Document Page    Adopt and Sign")
        self.run_step("Click Specific Footer Button In Adopt Your Signature Modal On Review Docusign Document Page", "Adopt and Sign")
        self._log_step("Sleep  3s  # Wait for sign popup disappear")
        self.run_step("Sleep", "3s", "# Wait for sign popup disappear")
        return None

    def adopt_and_sign_for_legal_on_review_docusign_document_page(self, adopt= True):
        '''Adopt And Sign For Legal On Review Docusign Document Page - MIGRATED\nAdopt and sign on review docusign document page.\n*Arguments:*\n- ${adopt} - (Boolean) True if the document is firstly to be signed. False otherwise.'''
        self._log_keyword_start("Adopt And Sign For Legal On Review Docusign Document Page")
        self.set_var("adopt", adopt)
        self._log_step("Return From Keyword If    not ${adopt}")
        self.run_step("Return From Keyword If", "not ${adopt}")
        self._log_step("${header}       Get Popup Header For Legal On Review Docusign Document Page")
        _result = self.run_step("Get Popup Header For Legal On Review Docusign Document Page")
        self.set_var("header", _result)
        self._log_step("Should Be Equal    ${header}    Adopt Your Signature    The expected 'Adopt Your Signature' header is not displayed.")
        self.run_step("Should Be Equal", "${header}", "Adopt Your Signature", "The expected 'Adopt Your Signature' header is not displayed.")
        self._log_step("Click Specific Footer Button In Adopt Your Signature Modal On Review Docusign Document Page    Adopt and Sign")
        self.run_step("Click Specific Footer Button In Adopt Your Signature Modal On Review Docusign Document Page", "Adopt and Sign")
        self._log_step("Sleep  3s  # Wait for sign popup disappear")
        self.run_step("Sleep", "3s", "# Wait for sign popup disappear")
        return None

    def fill_out_all_payment_information_on_review_docusign_document_page(self, payment_option= None, expirationyear= None):
        '''Fill Out All Payment Information On Review Docusign Document Page - MIGRATED\nFill out all payment information.\n*Argument(s):*\n- ${payment_option} - The payment method option that you want to select.\n- ${expirationYear} - The expirationYear for account.'''
        self._log_keyword_start("Fill Out All Payment Information On Review Docusign Document Page")
        self.set_var("payment_option", payment_option)
        self.set_var("expirationyear", expirationyear)
        self._log_step("#${paymentMethod_expected}    Create List    CREDIT / DEBIT    ACH TRANSFER")
        self._log_step("${paymentMethod_expected}=    Run Keyword If    '${ENVIRONMENT.lower()}' == 'qa2'    Create List CREDIT / DEBIT    ELSE    Create List CREDIT / DEBIT ACH TRANSFER")
        _result = self.run_step("Run Keyword If", "'${ENVIRONMENT.lower()}' == 'qa2'", "Create List CREDIT / DEBIT", "ELSE", "Create List CREDIT / DEBIT ACH TRANSFER")
        self.set_var("paymentMethod_expected", _result)
        self._log_step("${list_paymentMethod}    Get List Of Payment Method On Review Docusign Document Page")
        _result = self.run_step("Get List Of Payment Method On Review Docusign Document Page")
        self.set_var("list_paymentMethod", _result)
        self._log_step("Lists Should Be Equal    ${paymentMethod_expected}    ${list_paymentMethod}    The list of payment method is not displayed as expected.")
        self.run_step("Lists Should Be Equal", "${paymentMethod_expected}", "${list_paymentMethod}", "The list of payment method is not displayed as expected.")
        self._log_step("Click Payment Method Button By Name On Review Docusign Document Page    ${payment_option}")
        self.run_step("Click Payment Method Button By Name On Review Docusign Document Page", "${payment_option}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    FirstName    ${PAYMENT_INFORMATION['firstName']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "FirstName", "${PAYMENT_INFORMATION['firstName']}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    LastName    ${PAYMENT_INFORMATION['lastName']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "LastName", "${PAYMENT_INFORMATION['lastName']}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    CardNumber    ${PAYMENT_INFORMATION['debitCard']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "CardNumber", "${PAYMENT_INFORMATION['debitCard']}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    cardExpMonth    ${PAYMENT_INFORMATION['expirationMonth']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "cardExpMonth", "${PAYMENT_INFORMATION['expirationMonth']}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    cardExpYear    ${expirationYear}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "cardExpYear", "${expirationYear}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    CardSecurityCode    ${PAYMENT_INFORMATION['cvv']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "CardSecurityCode", "${PAYMENT_INFORMATION['cvv']}")
        self._log_step("Click Specific Footer Button In Signature Modal On Review Docusign Document Page    Next")
        self.run_step("Click Specific Footer Button In Signature Modal On Review Docusign Document Page", "Next")
        self._log_step("Confirm Eidt Card Information Popup Displayed On Review Docusign Document Page")
        self.run_step("Confirm Eidt Card Information Popup Displayed On Review Docusign Document Page")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    cardStreetAddress    ${PAYMENT_INFORMATION['address']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "cardStreetAddress", "${PAYMENT_INFORMATION['address']}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    cardCity    ${PAYMENT_INFORMATION['city']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "cardCity", "${PAYMENT_INFORMATION['city']}")
        self._log_step("Select Option For Specific Payment Field On Review Docusign Document Page    cardCountry    ${PAYMENT_INFORMATION['country']}")
        self.run_step("Select Option For Specific Payment Field On Review Docusign Document Page", "cardCountry", "${PAYMENT_INFORMATION['country']}")
        self._log_step("Select Option For Specific Payment Field On Review Docusign Document Page    cardState    ${PAYMENT_INFORMATION['state']}")
        self.run_step("Select Option For Specific Payment Field On Review Docusign Document Page", "cardState", "${PAYMENT_INFORMATION['state']}")
        self._log_step("Input Into Payment Field By Name On Review Docusign Document Page    cardZipCode    ${PAYMENT_INFORMATION['postalCode']}")
        self.run_step("Input Into Payment Field By Name On Review Docusign Document Page", "cardZipCode", "${PAYMENT_INFORMATION['postalCode']}")
        return None
