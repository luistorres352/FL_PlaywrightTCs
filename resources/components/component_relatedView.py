from library.robot_resource_base import RobotResourceBase


class ComponentRelatedView(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self._variables["QUICK_LINK_DIC"] = "Payment Methods=blng__AccountPaymentMethods__r    Payments=blng__Payments__r    Approval History=ProcessSteps    Cases=Cases__r    Pre-Auth Transactions=Pre_Auth_Transactions__r    Invoices=blng__AccountInvoices__r"
        self.__locTemplate_block_pageHeader_cRelatedView = "xpath=//div[contains(@class,'oneContent active')]//div[contains(@class,'page-header')]//*[.='__NAME__']    # Replace __NAME__ with page name."
        self._variables["locTemplate_block_pageHeader_cRelatedView"] = self.__locTemplate_block_pageHeader_cRelatedView
        self.__locTemplate_block_columns_cRelatedView = "xpath=(//div[contains(@class,'oneContent active')]//tbody//tr[__ROW__]/td[1]/following-sibling::*[not(.='Select item __ROW__')])    # Replace __ROW__ with row index."
        self._variables["locTemplate_block_columns_cRelatedView"] = self.__locTemplate_block_columns_cRelatedView
        self.__locTemplate_link_nameColumn_cRelatedView = "xpath=(//div[contains(@class,'oneContent active')]//a[contains(.,'__NAME__')])[last()]   # Replace __NAME__ with specific text in name column."
        self._variables["locTemplate_link_nameColumn_cRelatedView"] = self.__locTemplate_link_nameColumn_cRelatedView
        self.__loc_block_breadcrumb_cRelatedView = "xpath=//div[contains(@class,'oneContent active')]//nav[@role='navigation']"
        self._variables["loc_block_breadcrumb_cRelatedView"] = self.__loc_block_breadcrumb_cRelatedView
        self.__loc_img_active_cRelatedView = "xpath=//table[.//span[@title='Active']]//td[.='Active']//lightning-primitive-input-checkbox[@checked]"
        self._variables["loc_img_active_cRelatedView"] = self.__loc_img_active_cRelatedView
        self.__loc_block_tableRow_cRelatedView = "xpath=//div[contains(@class,'oneContent active')]//tbody//tr"
        self._variables["loc_block_tableRow_cRelatedView"] = self.__loc_block_tableRow_cRelatedView
        self.__locTemplate_link_name_cRelatedView = "xpath=//div[contains(@class,'oneContent active')]//tbody//tr[__INDEX__]//th//a   # Replace __INDEX__ with row num."
        self._variables["locTemplate_link_name_cRelatedView"] = self.__locTemplate_link_name_cRelatedView
        self.__locTemplate_link_columnName_cRelatedView = "xpath=//div[contains(@class,'oneContent active')]//a[.//span[contains(.,'__NAME__')]]   # Replace __NAME__ with column name."
        self._variables["locTemplate_link_columnName_cRelatedView"] = self.__locTemplate_link_columnName_cRelatedView
        self.__locTemplate_block_sort_cRelatedView = "xpath=//div[contains(@class,'oneContent active')]//span[contains(@title,'__NAME__')]   # Replace __NAME__ with column name."
        self._variables["locTemplate_block_sort_cRelatedView"] = self.__locTemplate_block_sort_cRelatedView
        self.__locTemplate_btn_dropdownButton_cRelatedView = "xpath=//div[contains(@class,'actionMenu')]//a[contains(.,'__NAME__')]    # Replace __NAME__ with name of dropdown button."
        self._variables["locTemplate_btn_dropdownButton_cRelatedView"] = self.__locTemplate_btn_dropdownButton_cRelatedView
        self.__locTemplate_text_valueInSpecificRow_cRecentlyViewed = "xpath=(//div[contains(@class,'oneContent active')]//tbody//tr[__INDEX__]//td)    # Replace __INDEX__ with specific row name."
        self._variables["locTemplate_text_valueInSpecificRow_cRecentlyViewed"] = self.__locTemplate_text_valueInSpecificRow_cRecentlyViewed
        self.__locTemplate_link_breadcrums_cRelatedView = "xpath=//nav[@aria-label='Breadcrumbs']//a[contains(.,'__LINK__')]   # Replace __LINK__ with the breadcrums link name."
        self._variables["locTemplate_link_breadcrums_cRelatedView"] = self.__locTemplate_link_breadcrums_cRelatedView
        self.__locTemplate_txt_columnValues_cRelatedView = "xpath=(//div[contains(@class,'oneContent active')]//table//td[__INDEX__]//a)    # Replace __INDEX__ with the column index."
        self._variables["locTemplate_txt_columnValues_cRelatedView"] = self.__locTemplate_txt_columnValues_cRelatedView
        self.__loc_link_specificName_cRelatedView = "xpath=//tr[.//img[@class='slds-truncate checked']]/th//a"
        self._variables["loc_link_specificName_cRelatedView"] = self.__loc_link_specificName_cRelatedView
        self.__loc_text_thValueInSpecificRow_cRecentlyViewed = "xpath=(//div[contains(@class,'oneContent active')]//tbody//th)    # Replace __INDEX__ with specific row name."
        self._variables["loc_text_thValueInSpecificRow_cRecentlyViewed"] = self.__loc_text_thValueInSpecificRow_cRecentlyViewed

    def verify_related_view_page_by_name_loaded(self, txt_name= None):
        '''Verify Related View Page By Name Loaded - MIGRATED\nVerify whether the related view page by name loaded or not.\n*Argument:*\n- ${txt_name} - Text of page name.\n- ${isWebMD} - (Boolean) True if the WebMD process. False otherwise.'''
        self._log_keyword_start("Verify Related View Page By Name Loaded")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_pageHeader_cRelatedView}    Replace String    ${locTemplate_block_pageHeader_cRelatedView}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_pageHeader_cRelatedView}", "__NAME__", "${txt_name}")
        self.set_var("block_pageHeader_cRelatedView", _result)
        self._log_step("Wait Until Keyword Succeeds    2min    2s   Wait Until Element Is Visible     ${block_pageHeader_cRelatedView}    ${WAIT}    The '${txt_name}' page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2min", "2s", "Wait Until Element Is Visible", "${block_pageHeader_cRelatedView}", "${WAIT}", "The '${txt_name}' page is not visible.")
        quick_link_dic = {
            "Payment Methods": "blng__AccountPaymentMethods__r",
            "Payments": "blng__Payments__r",
            "Approval History": "ProcessSteps",
            "Cases": "Cases__r",
            "Pre-Auth Transactions": "Pre_Auth_Transactions__r",
            "Invoices": "blng__AccountInvoices__r",
            "Account Source Systems": "Source_System_Details__r",
            "Line Items": "Apttus_Proposal__R00",
        }
        mapped_name = quick_link_dic.get(str(txt_name), txt_name)
        self.set_var("txt_name", mapped_name)
        self._log_step("${txt_name}    Replace String    ${txt_name}    ${SPACE}    ${EMPTY}")
        _result = self.run_step("Replace String", "${txt_name}", "${SPACE}", "${EMPTY}")
        self.set_var("txt_name", _result)
        self._log_step("Wait Until Keyword Succeeds    2mins  1s   Location Should Contain    ${txt_name}   The page is not '${txt_name}' details page.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "1s", "Location Should Contain", "${txt_name}", "The page is not '${txt_name}' details page.")
        return None

    def get_table_value_list_in_related_view_page(self, index= 1):
        '''Get Table Value List In Related View Page - MIGRATED\nGet the values in the table in related view page.\n*Argument:*\n- ${index} - Num of row.\n*Returns:*\n- ${tableValueList} - The values in the table.'''
        self._log_keyword_start("Get Table Value List In Related View Page")
        self.set_var("index", index)
        self._log_step("${tableValueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("tableValueList", _result)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${block_columns_cRelatedView}    Replace String    ${locTemplate_block_columns_cRelatedView}    __ROW__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_block_columns_cRelatedView}", "__ROW__", "${index}")
        self.set_var("block_columns_cRelatedView", _result)
        self._log_step("${bool}    Run Keyword And Return Status    Wait Until Keyword Succeeds    2m    1s    Wait Until Element Is Visible     ${block_columns_cRelatedView}    ${WAIT}    The table in popup is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Visible", "${block_columns_cRelatedView}", "${WAIT}", "The table in popup is not visible.")
        self.set_var("bool", _result)
        self._log_step("Return From Keyword If    not ${bool}    @{EMPTY}")
        self.run_step("Return From Keyword If", "not ${bool}", "@{EMPTY}")
        self._log_step("${count}    Get Element Count    ${block_columns_cRelatedView}")
        _result = self.run_step("Get Element Count", "${block_columns_cRelatedView}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_tableValues}    Get Text    ${block_columns_cRelatedView}\\[${index}]")
        _result = self.run_step("Get Text", "${block_columns_cRelatedView}\\[${index}]")
        self.set_var("txt_tableValues", _result)
        self._log_step("Append To List    ${tableValueList}    ${txt_tableValues}")
        self.run_step("Append To List", "${tableValueList}", "${txt_tableValues}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${tableValueList}")
        self.run_step("Return From Keyword", "${tableValueList}")
        return None

    def click_specific_name_link_in_related_view_page(self, txt_name= None):
        '''Click Specific Name Link In Related View Page - MIGRATED\nClicks specific name link in related view page.\n*Argument:*\n- ${txt_name} - Text of the specific result in name column.'''
        self._log_keyword_start("Click Specific Name Link In Related View Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_nameColumn_cRelatedView}    Replace String   ${locTemplate_link_nameColumn_cRelatedView}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_nameColumn_cRelatedView}", "__NAME__", "${txt_name}")
        self.set_var("link_nameColumn_cRelatedView", _result)
        self._log_step("${bool}    Run Keyword And Return Status    Wait Until Element Is Visible    ${link_nameColumn_cRelatedView}     ${WAIT}     The '${txt_name}' name link is not visible on related view page.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${link_nameColumn_cRelatedView}", "${WAIT}", "The '${txt_name}' name link is not visible on related view page.")
        self.set_var("bool", _result)
        self._log_step("Run Keyword If    not ${bool}    Run Keywords    Reload Page    AND Wait Until Element Is Visible ${link_nameColumn_cRelatedView} ${WAIT} The '${txt_name}' name link is not visible on related view page.")
        self.run_step("Run Keyword If", "not ${bool}", "Run Keywords", "Reload Page", "AND Wait Until Element Is Visible ${link_nameColumn_cRelatedView} ${WAIT} The '${txt_name}' name link is not visible on related view page.")
        self._log_step("Scroll To Element    ${link_nameColumn_cRelatedView}")
        self.run_step("Scroll To Element", "${link_nameColumn_cRelatedView}")
        self._log_step("Click Element Using Javascript   ${link_nameColumn_cRelatedView}")
        self.run_step("Click Element Using Javascript", "${link_nameColumn_cRelatedView}")
        return None

    def click_name_link_with_checked_checkbox_in_related_view_page(self):
        '''Click Name Link With Checked Checkbox In Related View Page - MIGRATED\nClicks name link with checked checkbox in related view page.'''
        self._log_keyword_start("Click Name Link With Checked Checkbox In Related View Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_specificName_cRelatedView}     ${WAIT}     The name link is not visible on related view page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_specificName_cRelatedView}", "${WAIT}", "The name link is not visible on related view page.")
        self._log_step("Click Element Using Javascript   ${loc_link_specificName_cRelatedView}")
        self.run_step("Click Element Using Javascript", "${loc_link_specificName_cRelatedView}")
        return None

    def click_specific_button_under_dropdown_in_related_view_page(self, txt_button= None):
        '''Click Specific Button Under Dropdown In Related View Page - MIGRATED\nClicks specific button under dropdown in related view page.\n*Argument:*\n- ${txt_button} - Text of the specific dropdown button.'''
        self._log_keyword_start("Click Specific Button Under Dropdown In Related View Page")
        self.set_var("txt_button", txt_button)
        self._log_step("${btn_dropdownButton_cRelatedView}    Replace String   ${locTemplate_btn_dropdownButton_cRelatedView}    __NAME__    ${txt_button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_dropdownButton_cRelatedView}", "__NAME__", "${txt_button}")
        self.set_var("btn_dropdownButton_cRelatedView", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_dropdownButton_cRelatedView}     ${WAIT}     The '${txt_button}' dropdown button is not visible on related view page.")
        self.run_step("Wait Until Element Is Visible", "${btn_dropdownButton_cRelatedView}", "${WAIT}", "The '${txt_button}' dropdown button is not visible on related view page.")
        self._log_step("Click Element   ${btn_dropdownButton_cRelatedView}")
        self.run_step("Click Element", "${btn_dropdownButton_cRelatedView}")
        return None

    def get_breadcrumb_text_in_related_view_page(self):
        '''Get Breadcrumb Text In Related View Page - MIGRATED\nGet the breadcrumb text at head section in related view page.\n*Returns:*\n- ${txt_breadcrumb} - Text of breadcrumb.'''
        self._log_keyword_start("Get Breadcrumb Text In Related View Page")
        self._log_step("Wait Until Element Is Visible     ${loc_block_breadcrumb_cRelatedView}    ${WAIT}    The breadcrumb is not visible in related view page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_breadcrumb_cRelatedView}", "${WAIT}", "The breadcrumb is not visible in related view page.")
        self._log_step("${txt_breadcrumb}    Get Text    ${loc_block_breadcrumb_cRelatedView}")
        _result = self.run_step("Get Text", "${loc_block_breadcrumb_cRelatedView}")
        self.set_var("txt_breadcrumb", _result)
        self._log_step("Return From Keyword    ${txt_breadcrumb}")
        self.run_step("Return From Keyword", "${txt_breadcrumb}")
        return None

    def confirm_active_is_checked_in_related_view_page(self):
        '''Confirm Active Is Checked In Related View Page - MIGRATED\nReturns a boolean indicating whether active's checkbox is checked on payment method page or not.\n*Returns:*\n- ${isChecked} - (Boolean) True if active's checkbox is checked. False otherwise.'''
        self._log_keyword_start("Confirm Active Is Checked In Related View Page")
        self._log_step("${isChecked}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_img_active_cRelatedView}    ${WAIT}    The check box of active is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_img_active_cRelatedView}", "${WAIT}", "The check box of active is not visible.")
        self.set_var("isChecked", _result)
        self._log_step("Return From Keyword    ${isChecked}")
        self.run_step("Return From Keyword", "${isChecked}")
        return None

    def get_count_of_table_row_in_related_view_page(self):
        '''Get Count Of Table Row In Related View Page - MIGRATED\nGet the count of table row in related view page.\n*Returns:*\n- ${count} - The count of row.'''
        self._log_keyword_start("Get Count Of Table Row In Related View Page")
        self._log_step("${isVisible}    Wait Until Keyword Succeeds    2m    2s    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_block_tableRow_cRelatedView}    ${WAIT}    The row is not visible on related view page.")
        _result = self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_block_tableRow_cRelatedView}", "${WAIT}", "The row is not visible on related view page.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible}     0")
        self.run_step("Return From Keyword If", "not ${isVisible}", "0")
        selector = self.get_var("loc_block_tableRow_cRelatedView")
        count = self.page.locator(selector.replace("xpath=", "")).count() if isinstance(selector, str) and selector.startswith("xpath=") else self.page.locator(str(selector)).count()
        self.set_var("count", count)
        self._log_step("Return From Keyword   ${count}")
        self.run_step("Return From Keyword", "${count}")
        return None

    def click_name_link_by_index_in_related_view_page(self, index= None):
        '''Click Name Link By Index In Related View Page - MIGRATED\nClick name link at column 2 by index in related view page.\n*Argument:*\n- ${index} - Num of row.'''
        self._log_keyword_start("Click Name Link By Index In Related View Page")
        self.set_var("index", index)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${link_name_cRelatedView}    Replace String    ${locTemplate_link_name_cRelatedView}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_link_name_cRelatedView}", "__INDEX__", "${index}")
        self.set_var("link_name_cRelatedView", _result)
        self._log_step("Wait Until Element Is Visible    ${link_name_cRelatedView}    ${WAIT}    The payment number link on row '${index}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_name_cRelatedView}", "${WAIT}", "The payment number link on row '${index}' is not visible.")
        self._log_step("Click Element Using Javascript    ${link_name_cRelatedView}")
        self.run_step("Click Element Using Javascript", "${link_name_cRelatedView}")
        return None

    def click_column_link_by_name_in_related_view_page(self, txt_name= None):
        '''Click Column Link By Name In Related View Page - MIGRATED\nClick column name link with given in related view page.\n*Argument:*\n- ${txt_name} - Text of column name'''
        self._log_keyword_start("Click Column Link By Name In Related View Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_columnName_cRelatedView}    Replace String   ${locTemplate_link_columnName_cRelatedView}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_columnName_cRelatedView}", "__NAME__", "${txt_name}")
        self.set_var("link_columnName_cRelatedView", _result)
        self._log_step("Wait Until Element Is Visible    ${link_columnName_cRelatedView}     ${WAIT}     The '${txt_name}' name link is not visible on related view page.")
        self.run_step("Wait Until Element Is Visible", "${link_columnName_cRelatedView}", "${WAIT}", "The '${txt_name}' name link is not visible on related view page.")
        self._log_step("Click Element Using Javascript   ${link_columnName_cRelatedView}")
        self.run_step("Click Element Using Javascript", "${link_columnName_cRelatedView}")
        return None

    def sort_records_by_column_name_in_order_in_related_view_page(self, txt_name= None, txt_order= "descending"):
        '''Sort Records By Column Name In Order In Related View Page - MIGRATED\nSort the records in the table in order with given by column name in related view page.\n*Argument:*\n- ${txt_order} - Text of order like ascending/descending.\n- ${txt_name} - Text of column name'''
        self._log_keyword_start("Sort Records By Column Name In Order In Related View Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_order", txt_order)
        self._log_step("# Click column name firstly to enable order name #")
        self._log_step("Click Column Link By Name In Related View Page    ${txt_name}")
        self.run_step("Click Column Link By Name In Related View Page", "${txt_name}")
        self._log_step("Sleep    2s    # Wait table loaded")
        self.run_step("Sleep", "2s", "# Wait table loaded")
        self._log_step("${block_sort_cRelatedView}    Replace String   ${locTemplate_block_sort_cRelatedView}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_sort_cRelatedView}", "__NAME__", "${txt_name}")
        self.set_var("block_sort_cRelatedView", _result)
        self._log_step("Wait Until Element Is Visible    ${block_sort_cRelatedView}     ${WAIT}     The '${txt_name}' name link is not visible on related view page.")
        self.run_step("Wait Until Element Is Visible", "${block_sort_cRelatedView}", "${WAIT}", "The '${txt_name}' name link is not visible on related view page.")
        self._log_step("${attrString}    Get Element Attribute    ${block_sort_cRelatedView}    class")
        _result = self.run_step("Get Element Attribute", "${block_sort_cRelatedView}", "class")
        self.set_var("attrString", _result)
        self._log_step("${status}    Run Keyword And Return Status    Should Contain    ${attrString}    ${txt_order}    The column has not in order '${txt_order}'.")
        _result = self.run_step("Run Keyword And Return Status", "Should Contain", "${attrString}", "${txt_order}", "The column has not in order '${txt_order}'.")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}    Run Keywords    Click Column Link By Name In Related View Page    ${txt_name}    AND    Sleep    2s    # Wait table loaded")
        self.run_step("Run Keyword If", "not ${status}", "Run Keywords", "Click Column Link By Name In Related View Page", "${txt_name}", "AND", "Sleep", "2s", "# Wait table loaded")
        return None

    def get_cell_text_from_table_in_related_view(self, rowindex= None, columnindex= None, link= "${False}"):
        '''Get Cell Text From Table In Related View - MIGRATED\nReturns the text by index of specific row name in Recently Viewed.\n*Argument:*\n- ${rowIndex} - The index of the specific row in Recently Viewed.\n- ${columnIndex} - The index of the specific column.\n- ${link} - Whether the cell has a link and need to get title for the cell text.\n*Returns:*\n- ${text} - The text of specific column and row.'''
        self._log_keyword_start("Get Cell Text From Table In Related View")
        self.set_var("rowindex", rowindex)
        self.set_var("columnindex", columnindex)
        self.set_var("link", link)
        self._log_step("${text_valueInSpecificRow_cRecentlyViewed}    Replace String    ${locTemplate_text_valueInSpecificRow_cRecentlyViewed}    __INDEX__    ${rowIndex}")
        _result = self.run_step("Replace String", "${locTemplate_text_valueInSpecificRow_cRecentlyViewed}", "__INDEX__", "${rowIndex}")
        self.set_var("text_valueInSpecificRow_cRecentlyViewed", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    1    Wait Until Element Is Visible    ${text_valueInSpecificRow_cRecentlyViewed}\\[${columnIndex}]    ${WAIT}    The '${rowIndex}' ROW and '${columnIndex}' Column view of filter is not loaded.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Wait Until Element Is Visible", "${text_valueInSpecificRow_cRecentlyViewed}\\[${columnIndex}]", "${WAIT}", "The '${rowIndex}' ROW and '${columnIndex}' Column view of filter is not loaded.")
        self._log_step("${locator}    Set Variable If    ${link}    ${text_valueInSpecificRow_cRecentlyViewed}\\[${columnIndex}]//a    ${text_valueInSpecificRow_cRecentlyViewed}\\[${columnIndex}]")
        _result = self.run_step("Set Variable If", "${link}", "${text_valueInSpecificRow_cRecentlyViewed}\\[${columnIndex}]//a", "${text_valueInSpecificRow_cRecentlyViewed}\\[${columnIndex}]")
        self.set_var("locator", _result)
        self._log_step("${title}    Get Element Attribute    ${locator}    title")
        _result = self.run_step("Get Element Attribute", "${locator}", "title")
        self.set_var("title", _result)
        self._log_step("${text}    Get Text    ${locator}")
        _result = self.run_step("Get Text", "${locator}")
        self.set_var("text", _result)
        self._log_step("${text}    Set Variable If    ${link}    ${title}    ${text}")
        _result = self.run_step("Set Variable If", "${link}", "${title}", "${text}")
        self.set_var("text", _result)
        self._log_step("Return From Keyword    ${text}")
        self.run_step("Return From Keyword", "${text}")
        return None

    def get_specific_column_list_from_table_in_related_view(self, columnindex= None):
        '''Get Specific Column List From Table In Related View - MIGRATED\nReturns specific column list by index of specific row name in Recently Viewed.\n*Argument:*\n- ${columnIndex} - The index of the specific column.\n*Returns:*\n- ${specificColumnList} - The text of specific column and row.'''
        self._log_keyword_start("Get Specific Column List From Table In Related View")
        self.set_var("columnindex", columnindex)
        self._log_step("${rowCount}    Get Count Of Table Row In Related View Page")
        _result = self.run_step("Get Count Of Table Row In Related View Page")
        self.set_var("rowCount", _result)
        self._log_step("${specificColumnList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("specificColumnList", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${rowCount}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${rowCount}+1")
        self._log_step("${index}    Convert To String     ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${value}   Get Cell Text From Table In Related View    ${index}    ${columnIndex}")
        _result = self.run_step("Get Cell Text From Table In Related View", "${index}", "${columnIndex}")
        self.set_var("value", _result)
        self._log_step("Append To List    ${specificColumnList}    ${value}")
        self.run_step("Append To List", "${specificColumnList}", "${value}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${specificColumnList}")
        self.run_step("Return From Keyword", "${specificColumnList}")
        return None

    def confirm_specific_breadcrums_link_displayed_in_related_view_page(self, txt_link= None):
        '''Confirm Specific Breadcrums Link Displayed In Related View Page - MIGRATED\nverify the given breadcrums link is displayed in related view page.\n*Argument(s):*\n- ${txt_link} - The name of breadcrums link.'''
        self._log_keyword_start("Confirm Specific Breadcrums Link Displayed In Related View Page")
        self.set_var("txt_link", txt_link)
        self._log_step("${loc_link_breadcrums}    Replace String    ${locTemplate_link_breadcrums_cRelatedView}    __LINK__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_link_breadcrums_cRelatedView}", "__LINK__", "${txt_link}")
        self.set_var("loc_link_breadcrums", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_link_breadcrums}     ${WAIT}     The '${txt_link}' breadcrums link is not visible on related view page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_breadcrums}", "${WAIT}", "The '${txt_link}' breadcrums link is not visible on related view page.")
        return None

    def click_specific_breadcrums_link_displayed_in_related_view_page(self, txt_link= None):
        '''Click Specific Breadcrums Link Displayed In Related View Page - MIGRATED\nClick the given breadcrums link in related view page.\n*Argument(s):*\n- ${txt_link} - The name of breadcrums link.'''
        self._log_keyword_start("Click Specific Breadcrums Link Displayed In Related View Page")
        self.set_var("txt_link", txt_link)
        self._log_step("${loc_link_breadcrums}    Replace String    ${locTemplate_link_breadcrums_cRelatedView}    __LINK__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_link_breadcrums_cRelatedView}", "__LINK__", "${txt_link}")
        self.set_var("loc_link_breadcrums", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_link_breadcrums}     ${WAIT}     The '${txt_link}' breadcrums link is not visible on related view page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_breadcrums}", "${WAIT}", "The '${txt_link}' breadcrums link is not visible on related view page.")
        self._log_step("Click Element    ${loc_link_breadcrums}")
        self.run_step("Click Element", "${loc_link_breadcrums}")
        return None

    def get_value_list_by_column_index_in_related_view_page(self, index= None):
        '''Get Value List By Column Index In Related View Page - MIGRATED\nGet value list under specific column by index in related view page.\n*Argument:*\n- ${index} - The index of the specific column in Recently Viewed.\n*Returns:*\n- ${valueList} - The list in column '${index}'.'''
        self._log_keyword_start("Get Value List By Column Index In Related View Page")
        self.set_var("index", index)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${count}    Get Count Of Table Row In Related View Page")
        _result = self.run_step("Get Count Of Table Row In Related View Page")
        self.set_var("count", _result)
        self._log_step("${valueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("valueList", _result)
        self._log_step("${txt_columnValues_cRelatedView}    Replace String    ${locTemplate_txt_columnValues_cRelatedView}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_txt_columnValues_cRelatedView}", "__INDEX__", "${index}")
        self.set_var("txt_columnValues_cRelatedView", _result)
        self._log_step("FOR    ${row}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${row}", "IN RANGE", "1", "${count}+1")
        self._log_step("Wait Until Element Is Visible    ${txt_columnValues_cRelatedView}\\[${row}]    ${WAIT}    The value under column '${index}' row '${row}' was not visible.")
        self.run_step("Wait Until Element Is Visible", "${txt_columnValues_cRelatedView}\\[${row}]", "${WAIT}", "The value under column '${index}' row '${row}' was not visible.")
        self._log_step("${text}    Get Text    ${txt_columnValues_cRelatedView}\\[${row}]")
        _result = self.run_step("Get Text", "${txt_columnValues_cRelatedView}\\[${row}]")
        self.set_var("text", _result)
        self._log_step("Append To List    ${valueList}    ${text}")
        self.run_step("Append To List", "${valueList}", "${text}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${valueList}")
        self.run_step("Return From Keyword", "${valueList}")
        return None

    def get_specific_th_value_by_row_index_in_related_view_page(self, index= None):
        '''Get Specific Th Value By Row Index In Related View Page - MIGRATED\nReturn the specific th value by row index.\n*Arguments:*\n- ${index} - The index of row.'''
        self._log_keyword_start("Get Specific Th Value By Row Index In Related View Page")
        self.set_var("index", index)
        self._log_step("Wait Until Keyword Succeeds    2m    1    Wait Until Element Is Visible    ${loc_text_thValueInSpecificRow_cRecentlyViewed}\\[${index}]    ${WAIT}    The '${index}' ROW view of th is not loaded.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Wait Until Element Is Visible", "${loc_text_thValueInSpecificRow_cRecentlyViewed}\\[${index}]", "${WAIT}", "The '${index}' ROW view of th is not loaded.")
        self._log_step("${text}    Get Text    ${loc_text_thValueInSpecificRow_cRecentlyViewed}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_text_thValueInSpecificRow_cRecentlyViewed}\\[${index}]")
        self.set_var("text", _result)
        self._log_step("Return From Keyword    ${text}")
        self.run_step("Return From Keyword", "${text}")
        return None

    def get_specific_column_th_list_from_table_in_related_view(self):
        '''Get Specific Column Th List From Table In Related View - MIGRATED\nReturns specific column list by index of specific row name in Recently Viewed.\n*Returns:*\n- ${specificColumnList} - The text of specific column and row.'''
        self._log_keyword_start("Get Specific Column Th List From Table In Related View")
        self._log_step("${rowCount}    Get Count Of Table Row In Related View Page")
        _result = self.run_step("Get Count Of Table Row In Related View Page")
        self.set_var("rowCount", _result)
        self._log_step("${specificColumnList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("specificColumnList", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${rowCount}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${rowCount}+1")
        self._log_step("${index}    Convert To String     ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${value}   Get Specific Th Value By Row Index In Related View Page    ${index}")
        _result = self.run_step("Get Specific Th Value By Row Index In Related View Page", "${index}")
        self.set_var("value", _result)
        self._log_step("Append To List    ${specificColumnList}    ${value}")
        self.run_step("Append To List", "${specificColumnList}", "${value}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${specificColumnList}")
        self.run_step("Return From Keyword", "${specificColumnList}")
        return None

    def wait_for_order_generated_in_related_view(self):
        '''Wait For Order Generated In Related View - MIGRATED\nWait for the order generated in Relate View.'''
        self._log_keyword_start("Wait For Order Generated In Related View")
        self._log_step("${count}    Get Count Of Table Row In Related View Page")
        _result = self.run_step("Get Count Of Table Row In Related View Page")
        self.set_var("count", _result)
        self._log_step("Run Keyword If    '${count}'=='0'    Run Keywords    Sleep    30s    AND Reload Page    AND Verify Related View Page By Name Loaded Orders")
        self.run_step("Run Keyword If", "'${count}'=='0'", "Run Keywords", "Sleep", "30s", "AND Reload Page", "AND Verify Related View Page By Name Loaded Orders")
        self._log_step("${count_1}    Get Count Of Table Row In Related View Page")
        _result = self.run_step("Get Count Of Table Row In Related View Page")
        self.set_var("count_1", _result)
        self._log_step("Run Keyword If    '${count_1}'=='0'    Fail")
        self.run_step("Run Keyword If", "'${count_1}'=='0'", "Fail")
        return None
