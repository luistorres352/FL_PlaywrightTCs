from library.robot_resource_base import RobotResourceBase


class PagePaymentAllocation(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_paymentAllocationFrame_pPaymentAllocation = "xpath=//iframe[@allowtransparency='true']"
        self._variables["loc_block_paymentAllocationFrame_pPaymentAllocation"] = self.__loc_block_paymentAllocationFrame_pPaymentAllocation
        self.__loc_block_header_pPaymentAllocation = "xpath=//header//span[contains(.,'Payment Allocation')]"
        self._variables["loc_block_header_pPaymentAllocation"] = self.__loc_block_header_pPaymentAllocation
        self.__locTemplate_text_cellValue_pPaymentAllocation = "xpath=(//div[.//p[@title='__TABLE__'] and not (contains(@class,'slds-hide')) and not(contains(@class,'slds-card__body')) and contains(@class, 'slds-card')]//tr)    ## Replace __TABLE__ with specific table name."
        self._variables["locTemplate_text_cellValue_pPaymentAllocation"] = self.__locTemplate_text_cellValue_pPaymentAllocation
        self.__loc_block_invoiceCheckbox_pPaymentAllocation = "xpath=((//div[.//p[@title='Unpaid Invoices Lines'] and not (contains(@class,'slds-hide')) and not(contains(@class,'slds-card__body')) and contains(@class, 'slds-card')]//tr)//input[not(contains(@class,'slds-hide'))and contains(@type,'checkbox')])    ## Replace __TABLE__ with specific table name."
        self._variables["loc_block_invoiceCheckbox_pPaymentAllocation"] = self.__loc_block_invoiceCheckbox_pPaymentAllocation
        self.__loc_button_allocate_pPaymentAllocation = "css=#AllocateButton"
        self._variables["loc_button_allocate_pPaymentAllocation"] = self.__loc_button_allocate_pPaymentAllocation
        self.__locTemplate_block_alert_pPaymentAllocation = "xpath=//*[contains(@style,'display: block') and .//*[contains(@role,'alert')]]//h2[contains(.,'__TEXT__')]    ## Replace __TEXT__ with specific message text."
        self._variables["locTemplate_block_alert_pPaymentAllocation"] = self.__locTemplate_block_alert_pPaymentAllocation

    def select_payement_allocations_frame(self):
        '''Select Payement Allocations Frame - MIGRATED\nSelect the Payement Allocations frame.'''
        self._log_keyword_start("Select Payement Allocations Frame")
        self._log_step("Wait Until Element Is Visible     ${loc_block_paymentAllocationFrame_pPaymentAllocation}    ${WAIT}    The Payement Allocations frame is not visible '${loc_block_paymentAllocationFrame_pPaymentAllocation}'.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_paymentAllocationFrame_pPaymentAllocation}", "${WAIT}", "The Payement Allocations frame is not visible '${loc_block_paymentAllocationFrame_pPaymentAllocation}'.")
        self._log_step("Select Frame    ${loc_block_paymentAllocationFrame_pPaymentAllocation}")
        self.run_step("Select Frame", "${loc_block_paymentAllocationFrame_pPaymentAllocation}")
        return None

    def verify_payment_allocations_page_loaded(self):
        '''Verify Payment Allocations Page Loaded - MIGRATED\nVerify the Payment Allocations page is loaded.'''
        self._log_keyword_start("Verify Payment Allocations Page Loaded")
        self._log_step("Select Payement Allocations Frame")
        self.run_step("Select Payement Allocations Frame")
        self._log_step("Wait Until Keyword Succeeds    120s    2s   Wait Until Element Is Visible    ${loc_block_header_pPaymentAllocation}    ${WAIT}    The Payement Allocations frame is not visible '${loc_block_header_pPaymentAllocation}'.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_block_header_pPaymentAllocation}", "${WAIT}", "The Payement Allocations frame is not visible '${loc_block_header_pPaymentAllocation}'.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_specific_table_row_value_on_payment_allocations_page(self, txt_table= None, index_row= None):
        '''Get Specific Table Row Value On Payment Allocations Page - MIGRATED\nReturns the required table row value on the Payment Allocations pag.\n*Arguments:*\n- ${txt_table} - The table title value.\n- ${index_row} - The index of the row.\n*Returns:*\n- ${value} - The value of the row.'''
        self._log_keyword_start("Get Specific Table Row Value On Payment Allocations Page")
        self.set_var("txt_table", txt_table)
        self.set_var("index_row", index_row)
        self._log_step("Select Payement Allocations Frame")
        self.run_step("Select Payement Allocations Frame")
        self._log_step("${loc_text_cellValue}    Set Variable    ${locTemplate_text_cellValue_pPaymentAllocation.replace('__TABLE__','${txt_table}')}\\[${index_row}][./td]")
        _result = self.run_step("Set Variable", "${locTemplate_text_cellValue_pPaymentAllocation.replace('__TABLE__','${txt_table}')}\\[${index_row}][./td]")
        self.set_var("loc_text_cellValue", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_text_cellValue}    ${WAIT}    The '${txt_table}' with index '${index_row}'value is not visible '${loc_text_cellValue}' on the Payement Allocation page.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_cellValue}", "${WAIT}", "The '${txt_table}' with index '${index_row}'value is not visible '${loc_text_cellValue}' on the Payement Allocation page.")
        self._log_step("${value}    Get Text    ${loc_text_cellValue}")
        _result = self.run_step("Get Text", "${loc_text_cellValue}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_specific_table_row_count_on_payment_allocations_page(self, txt_table= None):
        '''Get Specific Table Row Count On Payment Allocations Page - MIGRATED\nReturns the required table row count on the Payment Allocations pag.\n*Arguments:*\n- ${txt_table} - The table title value.\n*Returns:*\n- ${count} - The count of the row.'''
        self._log_keyword_start("Get Specific Table Row Count On Payment Allocations Page")
        self.set_var("txt_table", txt_table)
        self._log_step("Select Payement Allocations Frame")
        self.run_step("Select Payement Allocations Frame")
        self._log_step("${loc_text_cellValue}    Set Variable    ${locTemplate_text_cellValue_pPaymentAllocation.replace('__TABLE__','${txt_table}')}\\[./td]")
        _result = self.run_step("Set Variable", "${locTemplate_text_cellValue_pPaymentAllocation.replace('__TABLE__','${txt_table}')}\\[./td]")
        self.set_var("loc_text_cellValue", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Element Should Be Visible    ${loc_text_cellValue}    The '${txt_table}' row value is not visible '${loc_text_cellValue}' on the Payement Allocation page.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Element Should Be Visible", "${loc_text_cellValue}", "The '${txt_table}' row value is not visible '${loc_text_cellValue}' on the Payement Allocation page.")
        self._log_step("${count}    Get Element Count    ${loc_text_cellValue}")
        _result = self.run_step("Get Element Count", "${loc_text_cellValue}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_unpaid_invoice_checkbox_by_index_on_payment_allocations_page(self, index= None):
        '''Select Unpaid Invoice Checkbox By Index On Payment Allocations Page - MIGRATED\nSelects the unpaid invoice checkbox by the index on the Payment Allocations page.\n*Arguments:*\n- ${index} - The index of the checkbox'''
        self._log_keyword_start("Select Unpaid Invoice Checkbox By Index On Payment Allocations Page")
        self.set_var("index", index)
        self._log_step("Select Payement Allocations Frame")
        self.run_step("Select Payement Allocations Frame")
        self._log_step("Wait Until Element Is Visible     ${loc_block_invoiceCheckbox_pPaymentAllocation}\\[${index}]    ${WAIT}    The checkbox with index '${index}'value is not visible '${loc_block_invoiceCheckbox_pPaymentAllocation}\\[${index}]' on the Payement Allocation page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_invoiceCheckbox_pPaymentAllocation}\\[${index}]", "${WAIT}", "The checkbox with index '${index}'value is not visible '${loc_block_invoiceCheckbox_pPaymentAllocation}\\[${index}]' on the Payement Allocation page.")
        self._log_step("Click Element    ${loc_block_invoiceCheckbox_pPaymentAllocation}\\[${index}]")
        self.run_step("Click Element", "${loc_block_invoiceCheckbox_pPaymentAllocation}\\[${index}]")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_allocate_button_on_payment_allocations_page(self):
        '''Click Allocate Button On Payment Allocations Page - MIGRATED\nClicks the Allocate button on the Payment Allocations page.'''
        self._log_keyword_start("Click Allocate Button On Payment Allocations Page")
        self._log_step("Select Payement Allocations Frame")
        self.run_step("Select Payement Allocations Frame")
        self._log_step("Wait Until Element Is Visible     ${loc_button_allocate_pPaymentAllocation}    ${WAIT}    The Allocate button is not visible on the Payment Allocations page.")
        self.run_step("Wait Until Element Is Visible", "${loc_button_allocate_pPaymentAllocation}", "${WAIT}", "The Allocate button is not visible on the Payment Allocations page.")
        self._log_step("Click Element    ${loc_button_allocate_pPaymentAllocation}")
        self.run_step("Click Element", "${loc_button_allocate_pPaymentAllocation}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_specific_message_is_displayed_on_payment_allocations_page(self, txt_message= None):
        '''Confirm Specific Message Is Displayed On Payment Allocations Page - MIGRATED\nConfirm whether the specific message is displayed on the Payment Allocations page.\n*Arguments:*\n- ${txt_message} - The text of message.'''
        self._log_keyword_start("Confirm Specific Message Is Displayed On Payment Allocations Page")
        self.set_var("txt_message", txt_message)
        self._log_step("Select Payement Allocations Frame")
        self.run_step("Select Payement Allocations Frame")
        self._log_step("${loc_block_alert}    Replace String    ${locTemplate_block_alert_pPaymentAllocation}    __TEXT__    ${txt_message}")
        _result = self.run_step("Replace String", "${locTemplate_block_alert_pPaymentAllocation}", "__TEXT__", "${txt_message}")
        self.set_var("loc_block_alert", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_block_alert}    ${WAIT}    The message '${txt_message}' is not visible on the Payment Allocations page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_alert}", "${WAIT}", "The message '${txt_message}' is not visible on the Payment Allocations page.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
