from library.robot_resource_base import RobotResourceBase


class PagePaymentCenter(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_makeAPayment_pPaymentCenter = "xpath=//div[@class='slds-card__body' and .//span[.='Make a Payment']]//div[contains(@class,'c-card')]"
        self._variables["loc_block_makeAPayment_pPaymentCenter"] = self.__loc_block_makeAPayment_pPaymentCenter
        self.__loc_block_header_pPaymentCenter = "xpath=//header//h2[.='Enter Payment Amount']"
        self._variables["loc_block_header_pPaymentCenter"] = self.__loc_block_header_pPaymentCenter
        self.__loc_input_enterPaymentAmount_pPaymentCenter = "xpath=//div[.//label[contains(.,'Enter Payment Total')]]//input"
        self._variables["loc_input_enterPaymentAmount_pPaymentCenter"] = self.__loc_input_enterPaymentAmount_pPaymentCenter
        self.__locTemplate_btn_nextCancel_pPaymentCenter = "css=button[name='__BUTTON__']    # Replace __BUTTON__ with button name."
        self._variables["locTemplate_btn_nextCancel_pPaymentCenter"] = self.__locTemplate_btn_nextCancel_pPaymentCenter
        self.__loc_txt_title_pPaymentCenter = "xpath=//div[@id='paymentMethod']//div[contains(@style,'center')]//span"
        self._variables["loc_txt_title_pPaymentCenter"] = self.__loc_txt_title_pPaymentCenter
        self.__locTemplate_block_folder_pPaymentCenter = "xpath=//nav//li[contains(@class,'nav')]//a[.='__NAME__']    # Replace __NAME__ with folder name."
        self._variables["locTemplate_block_folder_pPaymentCenter"] = self.__locTemplate_block_folder_pPaymentCenter
        self.__loc_radio_card_pPaymentCenter = "xpath=(//table[@id='paymentMethodTable']//input)"
        self._variables["loc_radio_card_pPaymentCenter"] = self.__loc_radio_card_pPaymentCenter
        self.__locTemplate_txt_cell_pPaymentCenter = "xpath=//table[@id='paymentMethodTable']//tr[__ROW__]//td[__COL__]    # Replace __ROW__ with row num, and __COL__ with column num."
        self._variables["locTemplate_txt_cell_pPaymentCenter"] = self.__locTemplate_txt_cell_pPaymentCenter
        self.__loc_btn_payNow_pPaymentCenter = "css=#paynowBtn"
        self._variables["loc_btn_payNow_pPaymentCenter"] = self.__loc_btn_payNow_pPaymentCenter
        self.__loc_btn_paymentModal_pPaymentCenter = "xpath=//div[contains(@class,'modal__content')]//button"
        self._variables["loc_btn_paymentModal_pPaymentCenter"] = self.__loc_btn_paymentModal_pPaymentCenter
        self.__locTemplate_btn_paymentModal_pPaymentCenter = "xpath=//div[contains(@class,'modal__content')]//button[.='__NAME__']    # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_paymentModal_pPaymentCenter"] = self.__locTemplate_btn_paymentModal_pPaymentCenter
        self.__locTemplate_block_paymentWay_pPaymentCenter = "xpath=//*[contains(@class,'slds-p-around_small') and contains(.,'__TEXT__')]    # Replace __TEXT__ with the specific payment way."
        self._variables["locTemplate_block_paymentWay_pPaymentCenter"] = self.__locTemplate_block_paymentWay_pPaymentCenter
        self.__locTemplate_btn_footerButton_pPaymentCenter = "css=.slds-col_bump-left #__BTN__Button    # Replace __BTN__ with footer button name."
        self._variables["locTemplate_btn_footerButton_pPaymentCenter"] = self.__locTemplate_btn_footerButton_pPaymentCenter
        self.__loc_iframe_frame_pPaymentCenter = "xpath=//iframe[@title='accessibility title']"
        self._variables["loc_iframe_frame_pPaymentCenter"] = self.__loc_iframe_frame_pPaymentCenter
        self.__loc_block_invoiceRecord_pPaymentCenter = "xpath=//table[@id='invoiceList']//tbody//tr"
        self._variables["loc_block_invoiceRecord_pPaymentCenter"] = self.__loc_block_invoiceRecord_pPaymentCenter
        self.__locTemplate_btn_invoice_pPaymentCenter = "xpath=//tr[contains(.,'__INDEX__')]//label    # Replace __INDEX__ with row number."
        self._variables["locTemplate_btn_invoice_pPaymentCenter"] = self.__locTemplate_btn_invoice_pPaymentCenter
        self.__loc_text_invoiceNumber_pPaymentCenter = "xpath=(//div[@class='blngPaymentSummaryComp']//div[@class='slds-grid']//div[@style])"
        self._variables["loc_text_invoiceNumber_pPaymentCenter"] = self.__loc_text_invoiceNumber_pPaymentCenter
        self.__locTemplate_txt_paymentOption_pPaymentCenter = "xpath=//table[@id='invoiceList']//tbody//tr[__INDEX__]//button[contains(@class,'brand')]    # Replace __INDEX__ with row number."
        self._variables["locTemplate_txt_paymentOption_pPaymentCenter"] = self.__locTemplate_txt_paymentOption_pPaymentCenter
        self.__locTemplate_text_header_pPaymentCenter = "xpath=//div[contains(@id,'invoice')]//span[contains(text(),\"__HEADER__\")]  # Replace __HEADER__ with the text of header."
        self._variables["locTemplate_text_header_pPaymentCenter"] = self.__locTemplate_text_header_pPaymentCenter
        self.__locTemplate_btn_paymentOption_pPaymentCenter = "xpath=//tr[contains(.,'__INDEX__')]//button[.='__BUTTON__']  # Replace __INDEX__ with index of invoice and __BUTTON__ with payment option name."
        self._variables["locTemplate_btn_paymentOption_pPaymentCenter"] = self.__locTemplate_btn_paymentOption_pPaymentCenter
        self.__loc_text_paymentTotal_pPaymentCenter = "xpath=//div[@class='slds-grid' and contains(.,'Payment Total:')]//span"
        self._variables["loc_text_paymentTotal_pPaymentCenter"] = self.__loc_text_paymentTotal_pPaymentCenter
        self.__loc_row_product_pPaymentCenter = "xpath=//table[@id='invoiceLineList']//tr[@class='slds-hint-parent']  # Replace __NUM__ with invoice number."
        self._variables["loc_row_product_pPaymentCenter"] = self.__loc_row_product_pPaymentCenter
        self.__locTemplate_cell_product_pPaymentCenter = "${loc_row_product_pPaymentCenter}\\[__ROW__]/td  # Replace __ROW__ with the row value."
        self._variables["locTemplate_cell_product_pPaymentCenter"] = self.__locTemplate_cell_product_pPaymentCenter
        self.__locTemplate_btn_editIcon_pPaymentCenter = "${loc_row_product_pPaymentCenter}\\[__ROW__]//button  # Replace __ROW__ with the row value."
        self._variables["locTemplate_btn_editIcon_pPaymentCenter"] = self.__locTemplate_btn_editIcon_pPaymentCenter
        self.__locTemplate_input_paymentAmount_pPaymentCenter = "${locTemplate_cell_product_pPaymentCenter}\\[__COLUMN__]//input  # Replace __COLUMN__ with the column value."
        self._variables["locTemplate_input_paymentAmount_pPaymentCenter"] = self.__locTemplate_input_paymentAmount_pPaymentCenter

    def verify_payment_center_page_loaded(self):
        '''Verify Payment Center Page Loaded - MIGRATED\nVerify whether payment center page loaded'''
        self._log_keyword_start("Verify Payment Center Page Loaded")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible    ${loc_block_makeAPayment_pPaymentCenter}    ${WAIT}    The Enter Payment Amount header is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${loc_block_makeAPayment_pPaymentCenter}", "${WAIT}", "The Enter Payment Amount header is not visible.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_enter_payment_amount_popup_is_displayed_on_payment_center_page(self):
        '''Confirm Enter Payment Amount Popup Is Displayed On Payment Center Page - MIGRATED\nVerify whether the Enter Payment Amount popup is displayed on payment center page.'''
        self._log_keyword_start("Confirm Enter Payment Amount Popup Is Displayed On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_block_header_pPaymentCenter}    ${WAIT}    The Enter Payment Amount header is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_header_pPaymentCenter}", "${WAIT}", "The Enter Payment Amount header is not visible.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_invoice_number_by_index_in_payment_summary_section_on_payemnt_center_page(self, index= 1):
        '''Get Invoice Number By Index In Payment Summary Section On Payemnt Center Page - MIGRATED\nReturns the invoice number by index in Payment Summary section on Payment Center page.\n*Argument(s):*\n- ${index} - The index of the invoice number.\n*Returns:*\n- ${invoiceNumber} - The invoice number in Payment Summary section.'''
        self._log_keyword_start("Get Invoice Number By Index In Payment Summary Section On Payemnt Center Page")
        self.set_var("index", index)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_text_invoiceNumber_pPaymentCenter}    ${WAIT}    The invoice number is not displayed on the Payment Center page.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_text_invoiceNumber_pPaymentCenter}", "${WAIT}", "The invoice number is not displayed on the Payment Center page.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword If    not ${isDisplayed}")
        self.run_step("Return From Keyword If", "not ${isDisplayed}")
        self._log_step("${invoiceNumber}    Get Text    ${loc_text_invoiceNumber_pPaymentCenter}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_text_invoiceNumber_pPaymentCenter}\\[${index}]")
        self.set_var("invoiceNumber", _result)
        self._log_step("Return From Keyword    ${invoiceNumber}")
        self.run_step("Return From Keyword", "${invoiceNumber}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_invoice_by_index_on_payment_center_page(self, index= 1):
        '''Select Invoice By Index On Payment Center Page - MIGRATED\nClicks the invoice by index on select invoice page.\n*Argument(s):*\n- ${index} - Num of row.'''
        self._log_keyword_start("Select Invoice By Index On Payment Center Page")
        self.set_var("index", index)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${btn_invoice_pPaymentCenter}    Replace String    ${locTemplate_btn_invoice_pPaymentCenter}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_btn_invoice_pPaymentCenter}", "__INDEX__", "${index}")
        self.set_var("btn_invoice_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_invoice_pPaymentCenter}    ${WAIT}    The '${index}' invoice is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${btn_invoice_pPaymentCenter}", "${WAIT}", "The '${index}' invoice is not displayed on the Payment Center page.")
        self._log_step("Click Element    ${btn_invoice_pPaymentCenter}")
        self.run_step("Click Element", "${btn_invoice_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def enter_payment_amount_on_payment_center_page(self, txt_value= None):
        '''Enter Payment Amount On Payment Center Page - MIGRATED\nInput payment amount on payment center page.\n*Argument:*\n- ${txt_value} - The value to be entered.'''
        self._log_keyword_start("Enter Payment Amount On Payment Center Page")
        self.set_var("txt_value", txt_value)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_input_enterPaymentAmount_pPaymentCenter}    ${WAIT}    The input box of Enter Payment Amount is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_enterPaymentAmount_pPaymentCenter}", "${WAIT}", "The input box of Enter Payment Amount is not visible.")
        self._log_step("Input Text    ${loc_input_enterPaymentAmount_pPaymentCenter}    ${txt_value}")
        self.run_step("Input Text", "${loc_input_enterPaymentAmount_pPaymentCenter}", "${txt_value}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_button_by_name_in_enter_payment_amount_popup_on_payment_center_page(self, txt_name= None):
        '''Click Button By Name In Enter Payment Amount Popup On Payment Center Page - MIGRATED\nClick the button by name in Enter Payment Amount popup.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name In Enter Payment Amount Popup On Payment Center Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${btn_nextCancel_pPaymentCenter}    Replace String    ${locTemplate_btn_nextCancel_pPaymentCenter}    __BUTTON__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_nextCancel_pPaymentCenter}", "__BUTTON__", "${txt_name}")
        self.set_var("btn_nextCancel_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_nextCancel_pPaymentCenter}    ${WAIT}    The button is not visible in Enter Payment Amount popup.")
        self.run_step("Wait Until Element Is Visible", "${btn_nextCancel_pPaymentCenter}", "${WAIT}", "The button is not visible in Enter Payment Amount popup.")
        self._log_step("Click Element    ${btn_nextCancel_pPaymentCenter}")
        self.run_step("Click Element", "${btn_nextCancel_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_text_of_title_in_make_a_payment_on_payment_center_page(self):
        '''Get Text Of Title In Make A Payment On Payment Center Page - MIGRATED\nGet the title text in Make a Payment component On Payment Center page.\n*Returns:*\n- ${txt_title} - Text of page title.'''
        self._log_keyword_start("Get Text Of Title In Make A Payment On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_txt_title_pPaymentCenter}     ${WAIT}    The title is not visible in Make a Payment component.")
        self.run_step("Wait Until Element Is Visible", "${loc_txt_title_pPaymentCenter}", "${WAIT}", "The title is not visible in Make a Payment component.")
        self._log_step("${txt_title}    Get Text    ${loc_txt_title_pPaymentCenter}")
        _result = self.run_step("Get Text", "${loc_txt_title_pPaymentCenter}")
        self.set_var("txt_title", _result)
        self._log_step("Return From Keyword    ${txt_title}")
        self.run_step("Return From Keyword", "${txt_title}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_folder_by_name_in_make_a_payment_on_payment_center_page(self, txt_name= None):
        '''Click Folder By Name In Make A Payment On Payment Center Page - MIGRATED\nClick folder by name with given in Make a Payment.\n*Argument:*\n- ${txt_name} - Text of folder name.'''
        self._log_keyword_start("Click Folder By Name In Make A Payment On Payment Center Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${block_folder_pPaymentCenter}    Replace String    ${locTemplate_block_folder_pPaymentCenter}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_folder_pPaymentCenter}", "__NAME__", "${txt_name}")
        self.set_var("block_folder_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${block_folder_pPaymentCenter}    ${WAIT}    The folder '${txt_name}' is not visible in Make a Payment.")
        self.run_step("Wait Until Element Is Visible", "${block_folder_pPaymentCenter}", "${WAIT}", "The folder '${txt_name}' is not visible in Make a Payment.")
        self._log_step("Click Element    ${block_folder_pPaymentCenter}")
        self.run_step("Click Element", "${block_folder_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_radio_by_index_in_make_a_payment_on_payment_center_page(self, index= 1):
        '''Click Radio By Index In Make A Payment On Payment Center Page - MIGRATED\nClick radio by index with given in Make a Payment.\n*Argument:*\n- ${index} - The number of row.'''
        self._log_keyword_start("Click Radio By Index In Make A Payment On Payment Center Page")
        self.set_var("index", index)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_radio_card_pPaymentCenter}    ${WAIT}    The radio button at '${index}' is not visible in Make a Payment.")
        self.run_step("Wait Until Element Is Visible", "${loc_radio_card_pPaymentCenter}", "${WAIT}", "The radio button at '${index}' is not visible in Make a Payment.")
        self._log_step("Click Element Using Javascript     ${loc_radio_card_pPaymentCenter}\\[${index}]")
        self.run_step("Click Element Using Javascript", "${loc_radio_card_pPaymentCenter}\\[${index}]")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_cell_text_in_payment_method_table_on_payment_center_page(self, row= None, col= None):
        '''Get Cell Text In Payment Method Table On Payment Center Page - MIGRATED\nGet the cell text by row and column number with given in payment method table.\n*Argument:*\n- ${row} - The number of row.\n- ${col} - The number of column.\n*Returns:*\n- ${txt_cell} - Value of cell.'''
        self._log_keyword_start("Get Cell Text In Payment Method Table On Payment Center Page")
        self.set_var("row", row)
        self.set_var("col", col)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${txt_cell_pPaymentCenter}    Set Variable    ${locTemplate_txt_cell_pPaymentCenter.replace('__ROW__','${row}').replace('__COL__','${col}')}")
        _result = self.run_step("Set Variable", "${locTemplate_txt_cell_pPaymentCenter.replace('__ROW__','${row}').replace('__COL__','${col}')}")
        self.set_var("txt_cell_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${txt_cell_pPaymentCenter}    ${WAIT}    The text on row '${row}' and cloumn '${col}' is not visible in payment method table.")
        self.run_step("Wait Until Element Is Visible", "${txt_cell_pPaymentCenter}", "${WAIT}", "The text on row '${row}' and cloumn '${col}' is not visible in payment method table.")
        self._log_step("${txt_cell}    Get Text    ${txt_cell_pPaymentCenter}")
        _result = self.run_step("Get Text", "${txt_cell_pPaymentCenter}")
        self.set_var("txt_cell", _result)
        self._log_step("Return From Keyword    ${txt_cell}")
        self.run_step("Return From Keyword", "${txt_cell}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_pay_now_button_in_make_a_payment_on_payment_center_page(self):
        '''Click Pay Now Button In Make A Payment On Payment Center Page - MIGRATED\nClick Pay Now button in Make a Payment.'''
        self._log_keyword_start("Click Pay Now Button In Make A Payment On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_payNow_pPaymentCenter}    ${WAIT}    The Pay Now button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_payNow_pPaymentCenter}", "${WAIT}", "The Pay Now button is not visible.")
        self._log_step("Scroll To Bottom Of Page")
        self.run_step("Scroll To Bottom Of Page")
        self._log_step("Click Element Using Javascript    ${loc_btn_payNow_pPaymentCenter}")
        self.run_step("Click Element Using Javascript", "${loc_btn_payNow_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_button_name_in_payment_popup_on_payment_center_page(self):
        '''Get Button Name In Payment Popup On Payment Center Page - MIGRATED\nGet the button name in Payment popup.\n*Returns:*\n- ${buttonList} - The buttons in payment popup.'''
        self._log_keyword_start("Get Button Name In Payment Popup On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Keyword Succeeds    30s    1s   Wait Until Element Is Visible    ${loc_btn_paymentModal_pPaymentCenter}    ${WAIT}    The button in payment popup is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "30s", "1s", "Wait Until Element Is Visible", "${loc_btn_paymentModal_pPaymentCenter}", "${WAIT}", "The button in payment popup is not visible.")
        self._log_step("${count}    Get Element Count    ${loc_btn_paymentModal_pPaymentCenter}")
        _result = self.run_step("Get Element Count", "${loc_btn_paymentModal_pPaymentCenter}")
        self.set_var("count", _result)
        self._log_step("${buttonList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("buttonList", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_name}    Get Text    ${loc_btn_paymentModal_pPaymentCenter}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_btn_paymentModal_pPaymentCenter}\\[${index}]")
        self.set_var("txt_name", _result)
        self._log_step("Append To List    ${buttonList}    ${txt_name}")
        self.run_step("Append To List", "${buttonList}", "${txt_name}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${buttonList}")
        self.run_step("Return From Keyword", "${buttonList}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_payment_popup_is_visible_on_payment_center_page(self):
        '''Confirm Payment Popup Is Visible On Payment Center Page - MIGRATED\nVerify whether the payment popup is visible or not.'''
        self._log_keyword_start("Confirm Payment Popup Is Visible On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_paymentModal_pPaymentCenter}    30s    The button in payment popup is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_paymentModal_pPaymentCenter}", "30s", "The button in payment popup is not visible.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_button_by_name_in_payment_popup_on_payment_center_page(self, txt_name= None):
        '''Click Button By Name In Payment Popup On Payment Center Page - MIGRATED\nClick button by name with given in payment popup.\n*Argument:*\n- ${txt_name} - The name of button.'''
        self._log_keyword_start("Click Button By Name In Payment Popup On Payment Center Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${btn_paymentModal_pPaymentCenter}    Replace String    ${locTemplate_btn_paymentModal_pPaymentCenter}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_paymentModal_pPaymentCenter}", "__NAME__", "${txt_name}")
        self.set_var("btn_paymentModal_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_paymentModal_pPaymentCenter}    ${WAIT}    The button '${txt_name}' in payment popup is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_paymentModal_pPaymentCenter}", "${WAIT}", "The button '${txt_name}' in payment popup is not visible.")
        self._log_step("Click Element    ${btn_paymentModal_pPaymentCenter}")
        self.run_step("Click Element", "${btn_paymentModal_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_specific_payment_way_is_displayed_on_payment_center_page(self, txt_paymentway= None):
        '''Confirm Specific Payment Way Is Displayed On Payment Center Page - MIGRATED\nVerify whether the specific payment way is displayed on the Payment Center page or not.\n*Argument(s):*\n- ${txt_paymentWay} - The given text of payment way.'''
        self._log_keyword_start("Confirm Specific Payment Way Is Displayed On Payment Center Page")
        self.set_var("txt_paymentway", txt_paymentway)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${block_paymentWay_pPaymentCenter}    Replace String    ${locTemplate_block_paymentWay_pPaymentCenter}    __TEXT__    ${txt_paymentWay}")
        _result = self.run_step("Replace String", "${locTemplate_block_paymentWay_pPaymentCenter}", "__TEXT__", "${txt_paymentWay}")
        self.set_var("block_paymentWay_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${block_paymentWay_pPaymentCenter}    60s    The '${txt_paymentWay}' payment way is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${block_paymentWay_pPaymentCenter}", "60s", "The '${txt_paymentWay}' payment way is not displayed on the Payment Center page.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_specific_payment_way_on_payment_center_page(self, txt_paymentway= None):
        '''Click Specific Payment Way On Payment Center Page - MIGRATED\nClicks the specific payment way on the Payment Center page.\n*Argument(s):*\n- ${txt_paymentWay} - The given text of payment way.'''
        self._log_keyword_start("Click Specific Payment Way On Payment Center Page")
        self.set_var("txt_paymentway", txt_paymentway)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${block_paymentWay_pPaymentCenter}    Replace String    ${locTemplate_block_paymentWay_pPaymentCenter}    __TEXT__    ${txt_paymentWay}")
        _result = self.run_step("Replace String", "${locTemplate_block_paymentWay_pPaymentCenter}", "__TEXT__", "${txt_paymentWay}")
        self.set_var("block_paymentWay_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${block_paymentWay_pPaymentCenter}    ${WAIT}    The '${txt_paymentWay}' payment way is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${block_paymentWay_pPaymentCenter}", "${WAIT}", "The '${txt_paymentWay}' payment way is not displayed on the Payment Center page.")
        self._log_step("Click Element    ${block_paymentWay_pPaymentCenter}")
        self.run_step("Click Element", "${block_paymentWay_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_footer_button_by_name_on_payment_center_page(self, txt_button= None):
        '''Click Footer Button By Name On Payment Center Page - MIGRATED\nClicks the footer button by name on Payment Center page.\n*Argument(s):*\n- ${txt_button} - The name of footer button.'''
        self._log_keyword_start("Click Footer Button By Name On Payment Center Page")
        self.set_var("txt_button", txt_button)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${btn_footerButton_pPaymentCenter}    Replace String    ${locTemplate_btn_footerButton_pPaymentCenter}    __BTN__    ${txt_button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_footerButton_pPaymentCenter}", "__BTN__", "${txt_button}")
        self.set_var("btn_footerButton_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_footerButton_pPaymentCenter}    ${WAIT}    The '${txt_button}' button is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${btn_footerButton_pPaymentCenter}", "${WAIT}", "The '${txt_button}' button is not displayed on the Payment Center page.")
        self._log_step("Click Element Using Javascript    ${btn_footerButton_pPaymentCenter}")
        self.run_step("Click Element Using Javascript", "${btn_footerButton_pPaymentCenter}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_payment_center_frame(self):
        '''Select Payment Center Frame - MIGRATED\nSelect frame for payment center page.'''
        self._log_keyword_start("Select Payment Center Frame")
        self._log_step("Wait Until Keyword Succeeds    1mins    2s    Wait Until Element Is Visible      ${loc_iframe_frame_pPaymentCenter}    ${WAIT}    The iframe is not visible on payment center page.")
        self.run_step("Wait Until Keyword Succeeds", "1mins", "2s", "Wait Until Element Is Visible", "${loc_iframe_frame_pPaymentCenter}", "${WAIT}", "The iframe is not visible on payment center page.")
        self._log_step("Select Frame    ${loc_iframe_frame_pPaymentCenter}")
        self.run_step("Select Frame", "${loc_iframe_frame_pPaymentCenter}")
        return None

    def get_count_of_invoice_on_payment_center_page(self):
        '''Get Count Of Invoice On Payment Center Page - MIGRATED\nGet the count of invoice on payment center page.'''
        self._log_keyword_start("Get Count Of Invoice On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_block_invoiceRecord_pPaymentCenter}    ${WAIT}    The invoice is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_invoiceRecord_pPaymentCenter}", "${WAIT}", "The invoice is not visible.")
        self._log_step("${count}    Get Element Count    ${loc_block_invoiceRecord_pPaymentCenter}")
        _result = self.run_step("Get Element Count", "${loc_block_invoiceRecord_pPaymentCenter}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_active_payment_option_on_payment_center_page(self, index= 1):
        '''Get Active Payment Option On Payment Center Page - MIGRATED\nGet the text of active payment option.\n*Argument(s):*\n- ${index} - Num of row.\n*Returns:*\n- ${txt_paymentOption} - Text of payment option.'''
        self._log_keyword_start("Get Active Payment Option On Payment Center Page")
        self.set_var("index", index)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${txt_paymentOption_pPaymentCenter}    Replace String    ${locTemplate_txt_paymentOption_pPaymentCenter}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_txt_paymentOption_pPaymentCenter}", "__INDEX__", "${index}")
        self.set_var("txt_paymentOption_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${txt_paymentOption_pPaymentCenter}    ${WAIT}    The payment option in '${index}' invoice is not visible on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${txt_paymentOption_pPaymentCenter}", "${WAIT}", "The payment option in '${index}' invoice is not visible on the Payment Center page.")
        self._log_step("${txt_paymentOption}    Get Text    ${txt_paymentOption_pPaymentCenter}")
        _result = self.run_step("Get Text", "${txt_paymentOption_pPaymentCenter}")
        self.set_var("txt_paymentOption", _result)
        self._log_step("Return From Keyword    ${txt_paymentOption}")
        self.run_step("Return From Keyword", "${txt_paymentOption}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_specific_header_displayed_on_payment_center_page(self, txt_header= None):
        '''Confirm Specific Header Displayed On Payment Center Page - MIGRATED\nVerify whether the specific header is displayed on the Payment Center page or not.\n*Argument(s):*\n- ${txt_header} - The header of the page.'''
        self._log_keyword_start("Confirm Specific Header Displayed On Payment Center Page")
        self.set_var("txt_header", txt_header)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${loc_text_header_pPaymentCenter}    Replace String    ${locTemplate_text_header_pPaymentCenter}    __HEADER__    ${txt_header}")
        _result = self.run_step("Replace String", "${locTemplate_text_header_pPaymentCenter}", "__HEADER__", "${txt_header}")
        self.set_var("loc_text_header_pPaymentCenter", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pPaymentCenter}    ${WAIT}    The '${txt_header}' header is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pPaymentCenter}", "${WAIT}", "The '${txt_header}' header is not displayed on the Payment Center page.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_payment_total_in_payment_summary_section_on_payment_center_page(self):
        '''Get Payment Total In Payment Summary Section On Payment Center Page - MIGRATED\nReturns the value of Payment Total in Payment Summary section on Payment Center page.\n*Returns:*\n- ${paymentTotal} - The Payment Total in Payment Summary section.'''
        self._log_keyword_start("Get Payment Total In Payment Summary Section On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_text_paymentTotal_pPaymentCenter}    ${WAIT}    The Payment Total is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_paymentTotal_pPaymentCenter}", "${WAIT}", "The Payment Total is not displayed on the Payment Center page.")
        self._log_step("## Clicks on outside of invoice table to wait payment total update")
        self._log_step("Click Element    ${loc_text_paymentTotal_pPaymentCenter}")
        self.run_step("Click Element", "${loc_text_paymentTotal_pPaymentCenter}")
        self._log_step("${paymentTotal}    Get Text    ${loc_text_paymentTotal_pPaymentCenter}")
        _result = self.run_step("Get Text", "${loc_text_paymentTotal_pPaymentCenter}")
        self.set_var("paymentTotal", _result)
        self._log_step("Return From Keyword    ${paymentTotal}")
        self.run_step("Return From Keyword", "${paymentTotal}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_payment_option_by_invoice_index_on_payment_center_page(self, paymentoption= None, index= 1):
        '''Click Payment Option By Invoice Index On Payment Center Page - MIGRATED\nClicks on given payment option for specific Invoice on Payment Center page.\n*Argument(s):*\n- ${index} - The index of the invoice.\n- ${paymentOption} - The payment option button to be clicked.'''
        self._log_keyword_start("Click Payment Option By Invoice Index On Payment Center Page")
        self.set_var("paymentoption", paymentoption)
        self.set_var("index", index)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${loc_btn_paymentOption_pPaymentCenter}    Replace String    ${locTemplate_btn_paymentOption_pPaymentCenter}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_btn_paymentOption_pPaymentCenter}", "__INDEX__", "${index}")
        self.set_var("loc_btn_paymentOption_pPaymentCenter", _result)
        self._log_step("${loc_btn_paymentOption}    Replace String    ${loc_btn_paymentOption_pPaymentCenter}    __BUTTON__    ${paymentOption}")
        _result = self.run_step("Replace String", "${loc_btn_paymentOption_pPaymentCenter}", "__BUTTON__", "${paymentOption}")
        self.set_var("loc_btn_paymentOption", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_paymentOption}    ${WAIT}    The '${paymentOption}' option in index '${index}' invoice is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_paymentOption}", "${WAIT}", "The '${paymentOption}' option in index '${index}' invoice is not displayed on the Payment Center page.")
        self._log_step("Click Element    ${loc_btn_paymentOption}")
        self.run_step("Click Element", "${loc_btn_paymentOption}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_count_of_product_for_invoice_on_payment_center_page(self):
        '''Get Count Of Product For Invoice On Payment Center Page - MIGRATED\nReturns the count of product for invoice on Payment Center page.\n*Returns:*\n- ${productCount} - The count of product for specific invoice.'''
        self._log_keyword_start("Get Count Of Product For Invoice On Payment Center Page")
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_row_product_pPaymentCenter}    ${WAIT}    The product of invoice is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc_row_product_pPaymentCenter}", "${WAIT}", "The product of invoice is not displayed on the Payment Center page.")
        self._log_step("${productCount}    Get Element Count    ${loc_row_product_pPaymentCenter}")
        _result = self.run_step("Get Element Count", "${loc_row_product_pPaymentCenter}")
        self.set_var("productCount", _result)
        self._log_step("Return From Keyword    ${productCount}")
        self.run_step("Return From Keyword", "${productCount}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_product_value_for_invoice_by_column_on_payment_center_page(self, row= None, column= None):
        '''Get Product Value For Invoice By Column On Payment Center Page - MIGRATED\nReturns the specific value for specific invoice on Payment Center page.\n*Argument(s):*\n- ${row} - The row of product table.\n- ${column} - The column of product table.\n*Returns:*\n- ${value} - The value of specific column.'''
        self._log_keyword_start("Get Product Value For Invoice By Column On Payment Center Page")
        self.set_var("row", row)
        self.set_var("column", column)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${loc_cell_product}    Replace String    ${locTemplate_cell_product_pPaymentCenter}    __ROW__    ${row}")
        _result = self.run_step("Replace String", "${locTemplate_cell_product_pPaymentCenter}", "__ROW__", "${row}")
        self.set_var("loc_cell_product", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_cell_product}\\[${column}]    ${WAIT}    The row '${row}' column '${column}' value of the invoice is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc_cell_product}\\[${column}]", "${WAIT}", "The row '${row}' column '${column}' value of the invoice is not displayed on the Payment Center page.")
        self._log_step("${value}    Get Text    ${loc_cell_product}\\[${column}]")
        _result = self.run_step("Get Text", "${loc_cell_product}\\[${column}]")
        self.set_var("value", _result)
        self._log_step("${value}    Remove String Using Regexp    ${value}    USD&nbsp;")
        _result = self.run_step("Remove String Using Regexp", "${value}", "USD&nbsp;")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_edit_icon_under_payment_amount_for_invoice_on_payment_center_page(self, row= None):
        '''Click Edit Icon Under Payment Amount For Invoice On Payment Center Page - MIGRATED\nReturns the specific value for specific invoice on Payment Center page.\n*Argument(s):*\n- ${row} - The row of product table.'''
        self._log_keyword_start("Click Edit Icon Under Payment Amount For Invoice On Payment Center Page")
        self.set_var("row", row)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${loc_btn_editIcon}    Replace String    ${locTemplate_btn_editIcon_pPaymentCenter}    __ROW__    ${row}")
        _result = self.run_step("Replace String", "${locTemplate_btn_editIcon_pPaymentCenter}", "__ROW__", "${row}")
        self.set_var("loc_btn_editIcon", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_editIcon}    ${WAIT}    The row '${row}' edit icon of the invoice is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_editIcon}", "${WAIT}", "The row '${row}' edit icon of the invoice is not displayed on the Payment Center page.")
        self._log_step("Click Element    ${loc_btn_editIcon}")
        self.run_step("Click Element", "${loc_btn_editIcon}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_payment_amount_for_invoice_on_payment_center_page(self, row= None, column= None, amount= None):
        '''Input Payment Amount For Invoice On Payment Center Page - MIGRATED\nInput amount of specific product for specific invoice on Payment Center page.\n*Argument(s):*\n- ${row} - The row of product table.\n- ${column} - The column of product table.\n- ${amount} - The value of amount to be entered.'''
        self._log_keyword_start("Input Payment Amount For Invoice On Payment Center Page")
        self.set_var("row", row)
        self.set_var("column", column)
        self.set_var("amount", amount)
        self._log_step("Select Payment Center Frame")
        self.run_step("Select Payment Center Frame")
        self._log_step("${loc_input_paymentAmount}    Replace String    ${locTemplate_input_paymentAmount_pPaymentCenter}    __ROW__    ${row}")
        _result = self.run_step("Replace String", "${locTemplate_input_paymentAmount_pPaymentCenter}", "__ROW__", "${row}")
        self.set_var("loc_input_paymentAmount", _result)
        self._log_step("${loc}    Replace String    ${loc_input_paymentAmount}    __COLUMN__    ${column}")
        _result = self.run_step("Replace String", "${loc_input_paymentAmount}", "__COLUMN__", "${column}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Element Is Visible    ${loc}    ${WAIT}    The amount input of the invoice is not displayed on the Payment Center page.")
        self.run_step("Wait Until Element Is Visible", "${loc}", "${WAIT}", "The amount input of the invoice is not displayed on the Payment Center page.")
        self._log_step("${amount}    Convert To String    ${amount}")
        _result = self.run_step("Convert To String", "${amount}")
        self.set_var("amount", _result)
        self._log_step("Input Text    ${loc}    ${amount}")
        self.run_step("Input Text", "${loc}", "${amount}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
