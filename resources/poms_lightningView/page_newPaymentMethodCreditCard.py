from library.robot_resource_base import RobotResourceBase


class PageNewPaymentMethodCreditCard(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_frame_pNewPaymentMethodCreditCard = "xpath=//iframe[@title='accessibility title' and @scrolling='yes']"
        self._variables["loc_block_frame_pNewPaymentMethodCreditCard"] = self.__loc_block_frame_pNewPaymentMethodCreditCard
        self.__loc_block_inputRow_pNewPaymentMethodCreditCard = "xpath=//article[.//span[.='Payment Method']]//div[@class='slds-form-element__row']"
        self._variables["loc_block_inputRow_pNewPaymentMethodCreditCard"] = self.__loc_block_inputRow_pNewPaymentMethodCreditCard
        self.__loc_txt_header_pNewPaymentMethodCreditCard = "xpath=//header//h2//p"
        self._variables["loc_txt_header_pNewPaymentMethodCreditCard"] = self.__loc_txt_header_pNewPaymentMethodCreditCard
        self.__locTemplate_input_infoField_pNewPaymentMethodCreditCard = "xpath=//*[.//label[contains(.,'__NAME__')] and @class='slds-form-element']//input    # Replace __NAME__ with field name."
        self._variables["locTemplate_input_infoField_pNewPaymentMethodCreditCard"] = self.__locTemplate_input_infoField_pNewPaymentMethodCreditCard
        self.__locTemplate_dropdown_infoField_pNewPaymentMethodCreditCard = "xpath=//div[.//span[.='__NAME__'] and contains(@class,'uiInput')]//select    # Replace __NAME__ with dropdown name."
        self._variables["locTemplate_dropdown_infoField_pNewPaymentMethodCreditCard"] = self.__locTemplate_dropdown_infoField_pNewPaymentMethodCreditCard
        self.__loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard = "css=#autoCCPayDiv input"
        self._variables["loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard"] = self.__loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard
        self.__loc_bth_save_pNewPaymentMethodCreditCard = "css=#ccButtton"
        self._variables["loc_bth_save_pNewPaymentMethodCreditCard"] = self.__loc_bth_save_pNewPaymentMethodCreditCard
        self.__loc_txt_popupName_pNewPaymentMethodCreditCard = "xpath=//div[@class='slds-modal__container']//h2"
        self._variables["loc_txt_popupName_pNewPaymentMethodCreditCard"] = self.__loc_txt_popupName_pNewPaymentMethodCreditCard
        self.__loc_block_modalFooter_pNewPaymentMethodCreditCard = "css=.slds-modal__footer"
        self._variables["loc_block_modalFooter_pNewPaymentMethodCreditCard"] = self.__loc_block_modalFooter_pNewPaymentMethodCreditCard
        self.__locTemplate_btn_modalFooter_pNewPaymentMethodCreditCard = "xpath=//div[@class='slds-modal__footer']//button[.='__NAME__']    # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_modalFooter_pNewPaymentMethodCreditCard"] = self.__locTemplate_btn_modalFooter_pNewPaymentMethodCreditCard

    def verify_new_payment_method_credit_card_page_loaded(self):
        '''Verify New Payment Method Credit Card Page Loaded - MIGRATED\nVerify whether New Payment Method Credit Card page loaded or not.'''
        self._log_keyword_start("Verify New Payment Method Credit Card Page Loaded")
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_block_inputRow_pNewPaymentMethodCreditCard}    ${WAIT}    The New Payment Method Credit Card page is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_inputRow_pNewPaymentMethodCreditCard}", "${WAIT}", "The New Payment Method Credit Card page is not visible.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_header_text_on_new_payment_method_credit_card_page(self):
        '''Get Header Text On New Payment Method Credit Card Page - MIGRATED\nGet the text of header on New Payment Method Credit Card page.\n*Returns:*\n- ${txt_header} - Text of header.'''
        self._log_keyword_start("Get Header Text On New Payment Method Credit Card Page")
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("Wait Until Keyword Succeeds    2m    1    Wait Until Element Is Visible    ${loc_txt_header_pNewPaymentMethodCreditCard}    ${WAIT}    The header text is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Wait Until Element Is Visible", "${loc_txt_header_pNewPaymentMethodCreditCard}", "${WAIT}", "The header text is not visible.")
        self._log_step("${txt_header}    Get Text    ${loc_txt_header_pNewPaymentMethodCreditCard}")
        _result = self.run_step("Get Text", "${loc_txt_header_pNewPaymentMethodCreditCard}")
        self.set_var("txt_header", _result)
        self._log_step("Return From Keyword    ${txt_header}")
        self.run_step("Return From Keyword", "${txt_header}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_value_to_specific_field_on_new_payment_method_credit_card_page(self, txt_name= None, txt_value= None):
        '''Input Value To Specific Field On New Payment Method Credit Card Page - MIGRATED\nInput value to specific field with given on New Payment Method Credit Card page.\n*Argument(s):*\n- ${txt_name} - The field name like Billing Email/Billing Phone/Card Expiration Month/Street and so on.\n- ${txt_value} - The text to be entered.'''
        self._log_keyword_start("Input Value To Specific Field On New Payment Method Credit Card Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_value", txt_value)
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("${input_infoField_pNewPaymentMethodCreditCard}    Replace String    ${locTemplate_input_infoField_pNewPaymentMethodCreditCard}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_infoField_pNewPaymentMethodCreditCard}", "__NAME__", "${txt_name}")
        self.set_var("input_infoField_pNewPaymentMethodCreditCard", _result)
        self._log_step("Wait Until Element Is Visible    ${input_infoField_pNewPaymentMethodCreditCard}    ${WAIT}    The input box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${input_infoField_pNewPaymentMethodCreditCard}", "${WAIT}", "The input box of '${txt_name}' is not visible.")
        self._log_step("Input Text    ${input_infoField_pNewPaymentMethodCreditCard}    ${txt_value}")
        self.run_step("Input Text", "${input_infoField_pNewPaymentMethodCreditCard}", "${txt_value}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_option_from_dropdown_on_new_payment_method_credit_card_page(self, txt_name= None, txt_value= None):
        '''Select Option From Dropdown On New Payment Method Credit Card Page - MIGRATED\nSelect option from dropdown with givens on New Payment Method Credit Card page.\n*Argument(s):*\n- ${txt_name} - The field name like Card Expiration Month/Card Expiration Year/Select a Payment Gateway/Card Type/Country.\n- ${txt_value} - The option will be selected.'''
        self._log_keyword_start("Select Option From Dropdown On New Payment Method Credit Card Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_value", txt_value)
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("${dropdown_infoField_pNewPaymentMethodCreditCard}    Replace String    ${locTemplate_dropdown_infoField_pNewPaymentMethodCreditCard}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_infoField_pNewPaymentMethodCreditCard}", "__NAME__", "${txt_name}")
        self.set_var("dropdown_infoField_pNewPaymentMethodCreditCard", _result)
        self._log_step("Wait Until Element Is Visible    ${dropdown_infoField_pNewPaymentMethodCreditCard}    1m    The dropdown of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_infoField_pNewPaymentMethodCreditCard}", "1m", "The dropdown of '${txt_name}' is not visible.")
        self._log_step("Sleep    5s  # Wait for page loaded")
        self.run_step("Sleep", "5s", "# Wait for page loaded")
        self._log_step("Wait Loading Circle Completed")
        self.run_step("Wait Loading Circle Completed")
        self._log_step("Select From List By Label    ${dropdown_infoField_pNewPaymentMethodCreditCard}    ${txt_value}")
        self.run_step("Select From List By Label", "${dropdown_infoField_pNewPaymentMethodCreditCard}", "${txt_value}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_checkbox_of_automatic_payment_option_on_new_payment_method_credit_card_page(self):
        '''Select Checkbox Of Automatic Payment Option On New Payment Method Credit Card Page - MIGRATED\nClick the checkbox of Sign up for the automatic payment option.'''
        self._log_keyword_start("Select Checkbox Of Automatic Payment Option On New Payment Method Credit Card Page")
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("Scroll To Bottom Of Page")
        self.run_step("Scroll To Bottom Of Page")
        self._log_step("Sleep    2s    #wait for the checkbox display")
        self.run_step("Sleep", "2s", "#wait for the checkbox display")
        self._log_step("Wait Until Element Is Visible    ${loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard}    ${WAIT}    The checkbox of Sign up for the automatic payment option is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard}", "${WAIT}", "The checkbox of Sign up for the automatic payment option is not visible.")
        self._log_step("Select Checkbox    ${loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard}")
        self.run_step("Select Checkbox", "${loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard}")
        self._log_step("Checkbox Should Be Selected    ${loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard}")
        self.run_step("Checkbox Should Be Selected", "${loc_checkbox_autoCCPayDiv_pNewPaymentMethodCreditCard}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_save_button_on_new_payment_method_credit_card_page(self):
        '''Click Save Button On New Payment Method Credit Card Page - MIGRATED\nClick Save button at right top of New Payment Method Credit Card page.'''
        self._log_keyword_start("Click Save Button On New Payment Method Credit Card Page")
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_bth_save_pNewPaymentMethodCreditCard}    ${WAIT}    The save button is not visible on New Payment Method Credit Card page.")
        self.run_step("Wait Until Element Is Visible", "${loc_bth_save_pNewPaymentMethodCreditCard}", "${WAIT}", "The save button is not visible on New Payment Method Credit Card page.")
        self._log_step("Scroll To Element    ${loc_bth_save_pNewPaymentMethodCreditCard}")
        self.run_step("Scroll To Element", "${loc_bth_save_pNewPaymentMethodCreditCard}")
        self._log_step("Click Element Using Javascript    ${loc_bth_save_pNewPaymentMethodCreditCard}")
        self.run_step("Click Element Using Javascript", "${loc_bth_save_pNewPaymentMethodCreditCard}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_title_of_payment_method_popup_on_new_payment_method_credit_card_page(self):
        '''Get Title Of Payment Method Popup On New Payment Method Credit Card Page - MIGRATED\nGet the text of payment method on On New Payment Method Credit Card page.\n*Returns:*\n- ${txt_title} - Title text of payment method popup.'''
        self._log_keyword_start("Get Title Of Payment Method Popup On New Payment Method Credit Card Page")
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("Wait Until Keyword Succeeds    2m    1    Wait Until Element Is Visible    ${loc_txt_popupName_pNewPaymentMethodCreditCard}    ${WAIT}    The title of payment method is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Wait Until Element Is Visible", "${loc_txt_popupName_pNewPaymentMethodCreditCard}", "${WAIT}", "The title of payment method is not visible.")
        self._log_step("${txt_title}    Get Text    ${loc_txt_popupName_pNewPaymentMethodCreditCard}")
        _result = self.run_step("Get Text", "${loc_txt_popupName_pNewPaymentMethodCreditCard}")
        self.set_var("txt_title", _result)
        self._log_step("Return From Keyword    ${txt_title}")
        self.run_step("Return From Keyword", "${txt_title}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_button_list_from_payment_method_popup_on_new_payment_method_credit_card_page(self):
        '''Get Button List From Payment Method Popup On New Payment Method Credit Card Page - MIGRATED\nGet and returns the button list from payment method popup.\n*Returns:*\n- ${txt_btns} - Button list of payment method popup.'''
        self._log_keyword_start("Get Button List From Payment Method Popup On New Payment Method Credit Card Page")
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("Wait Until Keyword Succeeds   1m   1s   Element Should Be Visible   ${loc_block_modalFooter_pNewPaymentMethodCreditCard}    The modal footer of payment method is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Element Should Be Visible", "${loc_block_modalFooter_pNewPaymentMethodCreditCard}", "The modal footer of payment method is not visible.")
        self._log_step("${txt_btns}    Get Text    ${loc_block_modalFooter_pNewPaymentMethodCreditCard}")
        _result = self.run_step("Get Text", "${loc_block_modalFooter_pNewPaymentMethodCreditCard}")
        self.set_var("txt_btns", _result)
        self._log_step("Return From Keyword    ${txt_btns}")
        self.run_step("Return From Keyword", "${txt_btns}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_modal_footer_button_by_name_on_new_payment_method_credit_card_page(self, txt_name= None):
        '''Click Modal Footer Button By Name On New Payment Method Credit Card Page - MIGRATED\nClick modal footer button with given on the page.\n*Argument(s):*\n- ${txt_name} - The button name like Back to Account/Yes.'''
        self._log_keyword_start("Click Modal Footer Button By Name On New Payment Method Credit Card Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Select Payment Method Frame")
        self.run_step("Select Payment Method Frame")
        self._log_step("${btn_modalFooter_pNewPaymentMethodCreditCard}    Replace String    ${locTemplate_btn_modalFooter_pNewPaymentMethodCreditCard}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_modalFooter_pNewPaymentMethodCreditCard}", "__NAME__", "${txt_name}")
        self.set_var("btn_modalFooter_pNewPaymentMethodCreditCard", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_modalFooter_pNewPaymentMethodCreditCard}    ${WAIT}    The dropdown of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_modalFooter_pNewPaymentMethodCreditCard}", "${WAIT}", "The dropdown of '${txt_name}' is not visible.")
        self._log_step("Click Element    ${btn_modalFooter_pNewPaymentMethodCreditCard}")
        self.run_step("Click Element", "${btn_modalFooter_pNewPaymentMethodCreditCard}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_payment_method_frame(self):
        '''Select Payment Method Frame - MIGRATED\nSelect the iFrame on New Payment Method Credit Card page.'''
        self._log_keyword_start("Select Payment Method Frame")
        self._log_step("Wait Until Keyword Succeeds    30s    1s    Select Frame    ${loc_block_frame_pNewPaymentMethodCreditCard}")
        self.run_step("Wait Until Keyword Succeeds", "30s", "1s", "Select Frame", "${loc_block_frame_pNewPaymentMethodCreditCard}")
        return None

    def fill_out_specific_fields_on_new_payment_method_credit_card_page(self, fields= None, values= None):
        '''Fill Out Specific Fields On New Payment Method Credit Card Page - MIGRATED\nInput value to specific field with given on New Payment Method Credit Card page.\n*Argument(s):*\n- ${fields} - The fields to be inputed.\n- ${values} - The text to be entered.'''
        self._log_keyword_start("Fill Out Specific Fields On New Payment Method Credit Card Page")
        self.set_var("fields", fields)
        self.set_var("values", values)
        self._log_step("FOR    ${index}    IN RANGE    len(@{fields})")
        self.run_step("FOR", "${index}", "IN RANGE", "len(@{fields})")
        self._log_step("${value}    Get From Dictionary    ${values}    ${fields[${index}]}")
        _result = self.run_step("Get From Dictionary", "${values}", "${fields[${index}]}")
        self.set_var("value", _result)
        self._log_step("Run Keyword If    '${fields[${index}]}' in ['Select a Payment Gateway', 'Card Expiration Month', 'Card Expiration Year', 'Card Type', 'Country']    Select Option From Dropdown On New Payment Method Credit Card Page    ${fields[${index}]}    ${value}    ELSE Input Value To Specific Field On New Payment Method Credit Card Page ${fields[${index}]} ${value}")
        self.run_step("Run Keyword If", "'${fields[${index}]}' in ['Select a Payment Gateway', 'Card Expiration Month', 'Card Expiration Year', 'Card Type', 'Country']", "Select Option From Dropdown On New Payment Method Credit Card Page", "${fields[${index}]}", "${value}", "ELSE Input Value To Specific Field On New Payment Method Credit Card Page ${fields[${index}]} ${value}")
        self._log_step("END")
        self.run_step("END")
        return None
