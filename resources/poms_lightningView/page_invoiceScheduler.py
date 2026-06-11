from library.robot_resource_base import RobotResourceBase


class PageInvoiceScheduler(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_block_pageContent_pInvoiceScheduler = "xpath=//div[contains(@class,'maincontent') and .//div[contains(.,'__NAME__')]]    # Replace __NAME__ with page name."
        self._variables["locTemplate_block_pageContent_pInvoiceScheduler"] = self.__locTemplate_block_pageContent_pInvoiceScheduler
        self.__locTemplate_input_specifcField_pInvoiceScheduler = "xpath=//*[./label[contains(text(),'__NAME__')]]//input   # Replace __NAME__ with field name."
        self._variables["locTemplate_input_specifcField_pInvoiceScheduler"] = self.__locTemplate_input_specifcField_pInvoiceScheduler
        self.__loc_input_startTime_pInvoiceScheduler = "xpath=//*[./label[text()='Time']]//input"
        self._variables["loc_input_startTime_pInvoiceScheduler"] = self.__loc_input_startTime_pInvoiceScheduler
        self.__locTemplate_input_date_pInvoiceScheduler = "xpath=//*[./label[text()='__NAME__']]//input    #Replace __NAME__ with field name, e.g, Date, Invoice Date, Target Date."
        self._variables["locTemplate_input_date_pInvoiceScheduler"] = self.__locTemplate_input_date_pInvoiceScheduler
        self.__locTemplate_checkbox_specifcCheckbox_pInvoiceScheduler = "xpath=//lightning-input[ ./label[contains(.,'__NAME__')]]//input    # Replace '__NAME__' with checkbox name, e.g, Automatically Post Invoices"
        self._variables["locTemplate_checkbox_specifcCheckbox_pInvoiceScheduler"] = self.__locTemplate_checkbox_specifcCheckbox_pInvoiceScheduler
        self.__loc_block_choosenItem_pInvoiceScheduler = "xpath=//ul[contains(@id,'selected-list')]"
        self._variables["loc_block_choosenItem_pInvoiceScheduler"] = self.__loc_block_choosenItem_pInvoiceScheduler
        self.__locTemplate_dropdown_allDropdown_pInvoiceScheduler = "xpath=//div[contains(@class,'test-id__section')]//lightning-combobox[.//label[text()='__NAME__']]//div[contains(@class,'slds-combobox__form-element')]/button    # Replace '__NAME__' with Invoice Day Of Week, Target Day Of Week, Invoice Day Of Month, Target Day Of Week"
        self._variables["locTemplate_dropdown_allDropdown_pInvoiceScheduler"] = self.__locTemplate_dropdown_allDropdown_pInvoiceScheduler
        self.__locTemplate_option_inDropdown_pInvoiceScheduler = "xpath=//div[contains(@class,'test-id__section')]//lightning-combobox[.//label[text()='__NAME__']]//lightning-base-combobox-item[.//*[text()='__OPTION__']]"
        self._variables["locTemplate_option_inDropdown_pInvoiceScheduler"] = self.__locTemplate_option_inDropdown_pInvoiceScheduler
        self.__locTemplate_btn_specifcBtn_pInvoiceScheduler = "xpath=//button[@title='__NAME__']   #Replace '__NAME__' with Save, Cancel, Save & New"
        self._variables["locTemplate_btn_specifcBtn_pInvoiceScheduler"] = self.__locTemplate_btn_specifcBtn_pInvoiceScheduler
        self.__locTemplate_block_batch_pInvoiceScheduler = "xpath=//ul//div[contains(@data-value,'__NAME__')]    # Replace __NAME__ with  Batch 1, Batch 2"
        self._variables["locTemplate_block_batch_pInvoiceScheduler"] = self.__locTemplate_block_batch_pInvoiceScheduler
        self.__locTemplate_icon_move_pInvoiceScheduler = "xpath=//button[@title='__MOVE__']    # Replace __MOVE__ with Move selection to Available or Move selection to Chosen"
        self._variables["locTemplate_icon_move_pInvoiceScheduler"] = self.__locTemplate_icon_move_pInvoiceScheduler
        self.__locTemplate_row_specificRow_pInvoiceScheduler = "xpath=(//div[contains(@class,'oneContent active')]//lst-common-list[.//span[contains(.,'__NAME__')]]//tr[__ROW__]//lightning-primitive-custom-cell)   # Replace '__NAME__' with Invoice Runs, Invoice Scheduler History, replace '__ROW__' with row index"
        self._variables["locTemplate_row_specificRow_pInvoiceScheduler"] = self.__locTemplate_row_specificRow_pInvoiceScheduler
        self.__locTemplate_cell_linkCell_pInvoiceScheduler = "xpath=(//div[contains(@class,'oneContent active')]//lst-common-list[.//span[contains(.,'__NAME__')]]//tr[__ROW__]//lightning-primitive-custom-cell//a)   # Replace '__NAME__' with Invoice Runs, Invoice Scheduler History, replace '__ROW__' with row index"
        self._variables["locTemplate_cell_linkCell_pInvoiceScheduler"] = self.__locTemplate_cell_linkCell_pInvoiceScheduler
        self.__locTemplate_block_invoicesTable_pInvoiceScheduler = "xpath=//div[contains(@class,'oneContent active')]//table[.//span[@title='__COLUMN__']]   #Replace _COLUMN_ with column name of Invoices/Invoices Run table, eg. Account, Invoice Date and so on."
        self._variables["locTemplate_block_invoicesTable_pInvoiceScheduler"] = self.__locTemplate_block_invoicesTable_pInvoiceScheduler
        self.__loc_span_viewAll_pInvoiceScheduler = "xpath=//div[contains(@class,'oneContent active')]//span[@class='view-all-label']"
        self._variables["loc_span_viewAll_pInvoiceScheduler"] = self.__loc_span_viewAll_pInvoiceScheduler

    def verify_invoice_scheduler_page_loaded(self, txt_name= None):
        '''Verify Invoice Scheduler Page Loaded - MIGRATED\nVerify whether the Invoice Scheduler Page page by Invoice name loaded or not.\n*Argument:*\n- ${txt_name} - Text of Invoice name.'''
        self._log_keyword_start("Verify Invoice Scheduler Page Loaded")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_pageContent_pInvoiceScheduler}    Replace String    ${locTemplate_block_pageContent_pInvoiceScheduler}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_pageContent_pInvoiceScheduler}", "__NAME__", "${txt_name}")
        self.set_var("block_pageContent_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible     ${block_pageContent_pInvoiceScheduler}    ${WAIT}    The '${txt_name}' Invoice Scheduler page is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_pageContent_pInvoiceScheduler}", "${WAIT}", "The '${txt_name}' Invoice Scheduler page is not visible.")
        self._log_step("#New invoice modal")
        return None

    def input_value_to_specific_field_by_name_in_new_invoice_scheduler_modal(self, txt_name= None, txt= None):
        '''Input Value To Specific Field By Name In New Invoice Scheduler Modal - MIGRATED\nInput value to specific field by name in new Invoice Scheduler modal.\n*Argument:*\n- ${txt} - Text to be entered.\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Input Value To Specific Field By Name In New Invoice Scheduler Modal")
        self.set_var("txt_name", txt_name)
        self.set_var("txt", txt)
        self._log_step("${input_specifcField_pInvoiceScheduler}    Replace String    ${locTemplate_input_specifcField_pInvoiceScheduler}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_specifcField_pInvoiceScheduler}", "__NAME__", "${txt_name}")
        self.set_var("input_specifcField_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible     ${input_specifcField_pInvoiceScheduler}    ${WAIT}    The input box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${input_specifcField_pInvoiceScheduler}", "${WAIT}", "The input box of '${txt_name}' is not visible.")
        self._log_step("Input Text    ${input_specifcField_pInvoiceScheduler}    ${txt}")
        self.run_step("Input Text", "${input_specifcField_pInvoiceScheduler}", "${txt}")
        return None

    def choose_invoice_batch_in_new_invoice_scheduler_modal(self, batchname= "Batch 1"):
        '''Choose Invoice Batch In New Invoice Scheduler Modal - MIGRATED\nChoose specific batch in new Invoice Scheduler modal.\n*Arguments:*\n- ${batchName} - Batch name.'''
        self._log_keyword_start("Choose Invoice Batch In New Invoice Scheduler Modal")
        self.set_var("batchname", batchname)
        self._log_step("${block_batch_pInvoiceScheduler}     Replace String      ${locTemplate_block_batch_pInvoiceScheduler}   __NAME__   ${batchName}")
        _result = self.run_step("Replace String", "${locTemplate_block_batch_pInvoiceScheduler}", "__NAME__", "${batchName}")
        self.set_var("block_batch_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible    ${block_batch_pInvoiceScheduler}    ${WAIT}    The batch name is not visible in new Invoice Scheduler modal.")
        self.run_step("Wait Until Element Is Visible", "${block_batch_pInvoiceScheduler}", "${WAIT}", "The batch name is not visible in new Invoice Scheduler modal.")
        self._log_step("Click Element    ${block_batch_pInvoiceScheduler}")
        self.run_step("Click Element", "${block_batch_pInvoiceScheduler}")
        return None

    def click_move_icon_in_new_invoice_scheduler_modal(self, moveoption= "Move selection to Chosen"):
        '''Click Move Icon In New Invoice Scheduler Modal - MIGRATED\nClick choose icon to select or unselect batch in new Invoice Scheduler modal.\n*Arguments:*\n- ${moveOption} - Icon name.'''
        self._log_keyword_start("Click Move Icon In New Invoice Scheduler Modal")
        self.set_var("moveoption", moveoption)
        self._log_step("${icon_move_pInvoiceScheduler}     Replace String     ${locTemplate_icon_move_pInvoiceScheduler}    __MOVE__    ${moveOption}")
        _result = self.run_step("Replace String", "${locTemplate_icon_move_pInvoiceScheduler}", "__MOVE__", "${moveOption}")
        self.set_var("icon_move_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible    ${icon_move_pInvoiceScheduler}    ${WAIT}    The move icon is not visible in new Invoice Scheduler modal.")
        self.run_step("Wait Until Element Is Visible", "${icon_move_pInvoiceScheduler}", "${WAIT}", "The move icon is not visible in new Invoice Scheduler modal.")
        self._log_step("Click Element    ${icon_move_pInvoiceScheduler}")
        self.run_step("Click Element", "${icon_move_pInvoiceScheduler}")
        return None

    def input_date_into_date_field_in_new_invoice_scheduler_modal(self, fieldname= None, date= None):
        '''Input Date Into Date Field In New Invoice Scheduler Modal - MIGRATED\nInput date text into specific date field in new Invoice Scheduler modal.\n*Arguments:*\n- ${fieldName} - Field name.\n- ${date} - Date text.'''
        self._log_keyword_start("Input Date Into Date Field In New Invoice Scheduler Modal")
        self.set_var("fieldname", fieldname)
        self.set_var("date", date)
        self._log_step("${input_date_pInvoiceScheduler}     Replace String      ${locTemplate_input_date_pInvoiceScheduler}   __NAME__   ${fieldName}")
        _result = self.run_step("Replace String", "${locTemplate_input_date_pInvoiceScheduler}", "__NAME__", "${fieldName}")
        self.set_var("input_date_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible    ${input_date_pInvoiceScheduler}    ${WAIT}    The date field is not visible in new Invoice Scheduler modal.")
        self.run_step("Wait Until Element Is Visible", "${input_date_pInvoiceScheduler}", "${WAIT}", "The date field is not visible in new Invoice Scheduler modal.")
        self._log_step("Scroll To Element   ${input_date_pInvoiceScheduler}")
        self.run_step("Scroll To Element", "${input_date_pInvoiceScheduler}")
        self._log_step("Input Text    ${input_date_pInvoiceScheduler}    ${date}")
        self.run_step("Input Text", "${input_date_pInvoiceScheduler}", "${date}")
        return None

    def input_start_time_into_start_time_field_in_new_invoice_scheduler_modal(self, startdate= None):
        '''Input Start Time Into Start Time Field In New Invoice Scheduler Modal - MIGRATED\nInput start time text into start time field in new modal.\n*Arguments:*\n- ${startDate} - Start time text.'''
        self._log_keyword_start("Input Start Time Into Start Time Field In New Invoice Scheduler Modal")
        self.set_var("startdate", startdate)
        self._log_step("Wait Until Element Is Visible     ${loc_input_startTime_pInvoiceScheduler}    ${WAIT}    The start time field is not visible in new Invoice Scheduler modal.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_startTime_pInvoiceScheduler}", "${WAIT}", "The start time field is not visible in new Invoice Scheduler modal.")
        self._log_step("Scroll To ELement    ${loc_input_startTime_pInvoiceScheduler}")
        self.run_step("Scroll To ELement", "${loc_input_startTime_pInvoiceScheduler}")
        self._log_step("Click Element    ${loc_input_startTime_pInvoiceScheduler}")
        self.run_step("Click Element", "${loc_input_startTime_pInvoiceScheduler}")
        self._log_step("Click Element Using Javascript    ${loc_input_startTime_pInvoiceScheduler}")
        self.run_step("Click Element Using Javascript", "${loc_input_startTime_pInvoiceScheduler}")
        self._log_step("Clear Element Text    ${loc_input_startTime_pInvoiceScheduler}")
        self.run_step("Clear Element Text", "${loc_input_startTime_pInvoiceScheduler}")
        self._log_step("Input Text    ${loc_input_startTime_pInvoiceScheduler}    ${startDate}")
        self.run_step("Input Text", "${loc_input_startTime_pInvoiceScheduler}", "${startDate}")
        return None

    def select_specific_checkbox_in_new_invoice_scheduler_modal(self, checkboxname= None):
        '''Select Specific Checkbox In New Invoice Scheduler Modal - MIGRATED\nSelect checkbox by name in new Invoice Scheduler modal.\n*Arguments:*\n- ${checkboxName} - Checkbox name.'''
        self._log_keyword_start("Select Specific Checkbox In New Invoice Scheduler Modal")
        self.set_var("checkboxname", checkboxname)
        self._log_step("${loc_checkbox_specifcCheckbox_pInvoiceScheduler}    Replace String    ${locTemplate_checkbox_specifcCheckbox_pInvoiceScheduler}    __NAME__    ${checkboxName}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_specifcCheckbox_pInvoiceScheduler}", "__NAME__", "${checkboxName}")
        self.set_var("loc_checkbox_specifcCheckbox_pInvoiceScheduler", _result)
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}   2s   Page Should Contain Element     ${loc_checkbox_specifcCheckbox_pInvoiceScheduler}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Page Should Contain Element", "${loc_checkbox_specifcCheckbox_pInvoiceScheduler}")
        self._log_step("Scroll To Element    ${loc_checkbox_specifcCheckbox_pInvoiceScheduler}")
        self.run_step("Scroll To Element", "${loc_checkbox_specifcCheckbox_pInvoiceScheduler}")
        self._log_step("Click Element    ${loc_checkbox_specifcCheckbox_pInvoiceScheduler}")
        self.run_step("Click Element", "${loc_checkbox_specifcCheckbox_pInvoiceScheduler}")
        return None

    def get_the_choosen_item_in_invoice_batch_section_in_new_invoice_scheduler_modal(self):
        '''Get The Choosen Item In Invoice Batch Section In New Invoice Scheduler Modal - MIGRATED\nReturns the choosen item text in new Invoice Scheduler modal.\n*Returns:*\n- ${choosenItem} - The choosen item text.'''
        self._log_keyword_start("Get The Choosen Item In Invoice Batch Section In New Invoice Scheduler Modal")
        self._log_step("Wait Until Element Is Visible     ${loc_block_choosenItem_pInvoiceScheduler}    ${WAIT}    The choosen item is not visible in new Invoice Scheduler modal.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_choosenItem_pInvoiceScheduler}", "${WAIT}", "The choosen item is not visible in new Invoice Scheduler modal.")
        self._log_step("${choosenItem}    Get Text    ${loc_block_choosenItem_pInvoiceScheduler}")
        _result = self.run_step("Get Text", "${loc_block_choosenItem_pInvoiceScheduler}")
        self.set_var("choosenItem", _result)
        self._log_step("Return From Keyword    ${choosenItem}")
        self.run_step("Return From Keyword", "${choosenItem}")
        return None

    def click_dropdown_by_name_in_new_invoice_scheduler_modal(self, txt_name= None):
        '''Click Dropdown By Name In New Invoice Scheduler Modal - MIGRATED\nClick specific dropdown by name in new Invoice Scheduler modal.\n*Argument:*\n- ${txt_name} - Text of dropdown name.'''
        self._log_keyword_start("Click Dropdown By Name In New Invoice Scheduler Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${dropdown_allDropdown_pInvoiceScheduler}    Replace String    ${locTemplate_dropdown_allDropdown_pInvoiceScheduler}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_allDropdown_pInvoiceScheduler}", "__NAME__", "${txt_name}")
        self.set_var("dropdown_allDropdown_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible     ${dropdown_allDropdown_pInvoiceScheduler}    ${WAIT}    The '${txt_name}' dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_allDropdown_pInvoiceScheduler}", "${WAIT}", "The '${txt_name}' dropdown is not visible.")
        self._log_step("Scroll To Element    ${dropdown_allDropdown_pInvoiceScheduler}")
        self.run_step("Scroll To Element", "${dropdown_allDropdown_pInvoiceScheduler}")
        self._log_step("Click Element Using Javascript    ${dropdown_allDropdown_pInvoiceScheduler}")
        self.run_step("Click Element Using Javascript", "${dropdown_allDropdown_pInvoiceScheduler}")
        return None

    def click_option_by_name_in_new_invoice_scheduler_modal(self, txt_name= None, txt_option= None):
        '''Click Option By Name In New Invoice Scheduler Modal - MIGRATED\nClick specific option by name in new Invoice Scheduler modal.\n*Argument:*\n- ${txt_name} - Text of dropdown name.\n- ${txt_option} - Text of option name.'''
        self._log_keyword_start("Click Option By Name In New Invoice Scheduler Modal")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_option", txt_option)
        self._log_step("${option_inDropdown_pInvoiceScheduler}    Replace String    ${locTemplate_option_inDropdown_pInvoiceScheduler}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_option_inDropdown_pInvoiceScheduler}", "__NAME__", "${txt_name}")
        self.set_var("option_inDropdown_pInvoiceScheduler", _result)
        self._log_step("${option_inDropdown_pInvoiceScheduler}    Replace String    ${option_inDropdown_pInvoiceScheduler}    __OPTION__    ${txt_option}")
        _result = self.run_step("Replace String", "${option_inDropdown_pInvoiceScheduler}", "__OPTION__", "${txt_option}")
        self.set_var("option_inDropdown_pInvoiceScheduler", _result)
        self._log_step("${optionVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${option_inDropdown_pInvoiceScheduler}    ${WAIT}    The '${txt_option}' option in '${txt_name}' dropdown is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${option_inDropdown_pInvoiceScheduler}", "${WAIT}", "The '${txt_option}' option in '${txt_name}' dropdown is not visible.")
        self.set_var("optionVisible", _result)
        self._log_step("Run Keyword If    not(${optionVisible})    Click Dropdown By Name In New Invoice Scheduler Modal    ${txt_name}")
        self.run_step("Run Keyword If", "not(${optionVisible})", "Click Dropdown By Name In New Invoice Scheduler Modal", "${txt_name}")
        self._log_step("Click Element Using Javascript     ${option_inDropdown_pInvoiceScheduler}")
        self.run_step("Click Element Using Javascript", "${option_inDropdown_pInvoiceScheduler}")
        return None

    def select_option_under_dropdown_in_new_invoice_scheduler_modal(self, txt_dropdown= None, txt_option= None):
        '''Select Option Under Dropdown In New Invoice Scheduler Modal - MIGRATED\nSelect specific option under the dropdown in new Invoice Scheduler modal.\n*Argument:*\n- ${txt_dropdown} - Text of dropdown name.\n- ${txt_option} - Text of option name.'''
        self._log_keyword_start("Select Option Under Dropdown In New Invoice Scheduler Modal")
        self.set_var("txt_dropdown", txt_dropdown)
        self.set_var("txt_option", txt_option)
        self._log_step("Click Dropdown By Name In New Invoice Scheduler Modal    ${txt_dropdown}")
        self.run_step("Click Dropdown By Name In New Invoice Scheduler Modal", "${txt_dropdown}")
        self._log_step("Click Option By Name In New Invoice Scheduler Modal    ${txt_dropdown}    ${txt_option}")
        self.run_step("Click Option By Name In New Invoice Scheduler Modal", "${txt_dropdown}", "${txt_option}")
        return None

    def click_button_by_name_in_new_invoice_scheduler_modal(self, txt_name= None):
        '''Click Button By Name In New Invoice Scheduler Modal - MIGRATED\nClick button by name in new Invoice Scheduler modal.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name In New Invoice Scheduler Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_specifcBtn_pInvoiceScheduler}    Replace String    ${locTemplate_btn_specifcBtn_pInvoiceScheduler}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_pInvoiceScheduler}", "__NAME__", "${txt_name}")
        self.set_var("btn_specifcBtn_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_specifcBtn_pInvoiceScheduler}    ${WAIT}    The '${txt_name}' button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_specifcBtn_pInvoiceScheduler}", "${WAIT}", "The '${txt_name}' button is not visible.")
        self._log_step("Click Element    ${btn_specifcBtn_pInvoiceScheduler}")
        self.run_step("Click Element", "${btn_specifcBtn_pInvoiceScheduler}")
        self._log_step("# Invoice Scheduler relate page")
        return None

    def get_table_value_list_in_invoice_scheduler_page(self, tablename= None, index= 1):
        '''Get Table Value List In Invoice Scheduler Page - MIGRATED\nGet the values in the table in Invoice Scheduler page.\n*Argument:*\n- ${index} - Num of row.\n- ${tableName} - Table Name, Invoice Runs, Invoice Scheduler History.\n*Returns:*\n- ${tableValueList} - The values in the table.'''
        self._log_keyword_start("Get Table Value List In Invoice Scheduler Page")
        self.set_var("tablename", tablename)
        self.set_var("index", index)
        self._log_step("${tableValueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("tableValueList", _result)
        self._log_step("${row_specificRow_pInvoiceScheduler}    Replace String    ${locTemplate_row_specificRow_pInvoiceScheduler}    __ROW__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_row_specificRow_pInvoiceScheduler}", "__ROW__", "${index}")
        self.set_var("row_specificRow_pInvoiceScheduler", _result)
        self._log_step("${row_specificRow_pInvoiceScheduler}    Replace String    ${row_specificRow_pInvoiceScheduler}    __NAME__    ${tableName}")
        _result = self.run_step("Replace String", "${row_specificRow_pInvoiceScheduler}", "__NAME__", "${tableName}")
        self.set_var("row_specificRow_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible     ${row_specificRow_pInvoiceScheduler}    ${WAIT}    The table row is not visible.")
        self.run_step("Wait Until Element Is Visible", "${row_specificRow_pInvoiceScheduler}", "${WAIT}", "The table row is not visible.")
        self._log_step("${count}    Get Element Count    ${row_specificRow_pInvoiceScheduler}")
        _result = self.run_step("Get Element Count", "${row_specificRow_pInvoiceScheduler}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_tableValues}    Get Text    ${row_specificRow_pInvoiceScheduler}\\[${index}]")
        _result = self.run_step("Get Text", "${row_specificRow_pInvoiceScheduler}\\[${index}]")
        self.set_var("txt_tableValues", _result)
        self._log_step("Append To List    ${tableValueList}    ${txt_tableValues}")
        self.run_step("Append To List", "${tableValueList}", "${txt_tableValues}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${tableValueList}")
        self.run_step("Return From Keyword", "${tableValueList}")
        return None

    def get_link_cell_list_in_invoice_scheduler_page(self, tablename= None, index= 1):
        '''Get Link Cell List In Invoice Scheduler Page - MIGRATED\nGet the link cell values in the table in Invoice Scheduler page.\n*Argument:*\n- ${index} - Num of row.\n- ${tableName} - Table Name, Invoice Runs, Invoice Scheduler History.\n*Returns:*\n- ${tableValueList} - The values in the table.'''
        self._log_keyword_start("Get Link Cell List In Invoice Scheduler Page")
        self.set_var("tablename", tablename)
        self.set_var("index", index)
        self._log_step("${tableValueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("tableValueList", _result)
        self._log_step("${cell_linkCell_pInvoiceScheduler}    Replace String    ${locTemplate_cell_linkCell_pInvoiceScheduler}    __ROW__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_cell_linkCell_pInvoiceScheduler}", "__ROW__", "${index}")
        self.set_var("cell_linkCell_pInvoiceScheduler", _result)
        self._log_step("${cell_linkCell_pInvoiceScheduler}    Replace String    ${cell_linkCell_pInvoiceScheduler}    __NAME__    ${tableName}")
        _result = self.run_step("Replace String", "${cell_linkCell_pInvoiceScheduler}", "__NAME__", "${tableName}")
        self.set_var("cell_linkCell_pInvoiceScheduler", _result)
        self._log_step("Wait Until Element Is Visible     ${cell_linkCell_pInvoiceScheduler}    ${WAIT}    The link cell is not visible.")
        self.run_step("Wait Until Element Is Visible", "${cell_linkCell_pInvoiceScheduler}", "${WAIT}", "The link cell is not visible.")
        self._log_step("${count}    Get Element Count    ${cell_linkCell_pInvoiceScheduler}")
        _result = self.run_step("Get Element Count", "${cell_linkCell_pInvoiceScheduler}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_tableValues}    Get Text    ${cell_linkCell_pInvoiceScheduler}\\[${index}]")
        _result = self.run_step("Get Text", "${cell_linkCell_pInvoiceScheduler}\\[${index}]")
        self.set_var("txt_tableValues", _result)
        self._log_step("Append To List    ${tableValueList}    ${txt_tableValues}")
        self.run_step("Append To List", "${tableValueList}", "${txt_tableValues}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${tableValueList}")
        self.run_step("Return From Keyword", "${tableValueList}")
        return None

    def is_invoices_list_with_specific_column_displayed_on_invoice_scheduler_page(self, txt_column= None):
        '''Is Invoices List With Specific Column Displayed On Invoice Scheduler Page - MIGRATED\nReturns a boolean indicating whether the Invoices/Invoice Runs list with specific column displayed on Invoice related page.\n*Argument(s):*\n- ${txt_column} - Text of table column, eg. Account, Invoice Date and so on.\n*Returns:*\n- ${isDisplayed} - (Boolean) True if the list with specific column displayed. False otherwise.'''
        self._log_keyword_start("Is Invoices List With Specific Column Displayed On Invoice Scheduler Page")
        self.set_var("txt_column", txt_column)
        self._log_step("${block_invoicesTable_pInvoiceScheduler}    Replace String    ${locTemplate_block_invoicesTable_pInvoiceScheduler}    __COLUMN__    ${txt_column}")
        _result = self.run_step("Replace String", "${locTemplate_block_invoicesTable_pInvoiceScheduler}", "__COLUMN__", "${txt_column}")
        self.set_var("block_invoicesTable_pInvoiceScheduler", _result)
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Keyword Succeeds    60s     2s    Wait Until Element Is Visible    ${block_invoicesTable_pInvoiceScheduler}    ${WAIT}   The list with '${txt_column}' column is not displayed.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "60s", "2s", "Wait Until Element Is Visible", "${block_invoicesTable_pInvoiceScheduler}", "${WAIT}", "The list with '${txt_column}' column is not displayed.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        return None

    def click_view_all_button_on_invoice_scheduler_page(self):
        '''Click View All Button On Invoice Scheduler Page - MIGRATED\nClicks the View All button under invoices section.'''
        self._log_keyword_start("Click View All Button On Invoice Scheduler Page")
        self._log_step("Wait Until Keyword Succeeds    30s    1s   Wait Until Element Is Visible    ${loc_span_viewAll_pInvoiceScheduler}    ${WAIT}   The 'View All' button is not displayed under invoices section.")
        self.run_step("Wait Until Keyword Succeeds", "30s", "1s", "Wait Until Element Is Visible", "${loc_span_viewAll_pInvoiceScheduler}", "${WAIT}", "The 'View All' button is not displayed under invoices section.")
        self._log_step("Click Element Using Javascript   ${loc_span_viewAll_pInvoiceScheduler}")
        self.run_step("Click Element Using Javascript", "${loc_span_viewAll_pInvoiceScheduler}")
        return None
