from library.robot_resource_base import RobotResourceBase


class PageEditQuote(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_frame_pEditQuote = "xpath=//div[@class='oneAlohaPage']//iframe"
        self._variables["loc_iframe_frame_pEditQuote"] = self.__loc_iframe_frame_pEditQuote
        self.__loc_text_header_pEditQuote = "css=#pageLabel"
        self._variables["loc_text_header_pEditQuote"] = self.__loc_text_header_pEditQuote
        self.__loc_text_quoteId_pEditQuote = "css=#headerSubtitle"
        self._variables["loc_text_quoteId_pEditQuote"] = self.__loc_text_quoteId_pEditQuote
        self.__locTemplate_input_quoteInfo_cEditQuote = "css=sb-field-set-table-item[item='__NAME__'] sb-field#field input#myinput   # Replace '__NAME__' with field name, e.g, Contract_Term__c, SBQQ__TargetCustomerAmount__c"
        self._variables["locTemplate_input_quoteInfo_cEditQuote"] = self.__locTemplate_input_quoteInfo_cEditQuote
        self.__loc_text_popupHeader_pEditQuote = "css=sb-pricebook-dialog#pricebookDialog div[slot=\"title\"] sb-i18n"
        self._variables["loc_text_popupHeader_pEditQuote"] = self.__loc_text_popupHeader_pEditQuote
        self.__loc_btn_saveChoosePrice_pEditQuote = "css=sb-pricebook-dialog#pricebookDialog div.--desktop paper-button[slot='paper-button'] sb-i18n"
        self._variables["loc_btn_saveChoosePrice_pEditQuote"] = self.__loc_btn_saveChoosePrice_pEditQuote
        self.__loc_dropdown_choosePrice_pEditQuote = "xpath=//div[contains(@class,'sb-pricebook-dialog')]//select"
        self._variables["loc_dropdown_choosePrice_pEditQuote"] = self.__loc_dropdown_choosePrice_pEditQuote
        self.__locTemplate_btn_headerButton_pEditQuote = "css=sb-custom-action[name='__NAME__'] paper-button#mainButton   # Replace '__NAME__' with button name, e.g. Edit lines, Submit for Approval and Generate Document."
        self._variables["locTemplate_btn_headerButton_pEditQuote"] = self.__locTemplate_btn_headerButton_pEditQuote
        self.__loc_block_options_choosePrice_pEditQuote = "css=sb-pricebook-dialog#pricebookDialog sb-select#select select#myselect"
        self._variables["loc_block_options_choosePrice_pEditQuote"] = self.__loc_block_options_choosePrice_pEditQuote
        self.__locTemplate_column_productTable_cEditQuote = "css=sf-le-table-row[data-index='__INDEX__'] div[field='SBQQ___COLUMN___c']  # Replace __INDEX__with row number and _COLUMN_ with column name e.g.ProductName, ListPrice."
        self._variables["locTemplate_column_productTable_cEditQuote"] = self.__locTemplate_column_productTable_cEditQuote
        self.__locTemplate_cell_productTable_cEditQuote = "xpath=//div[./div[contains(.,'__CODE__')]]/div[contains(@field,'__COLUMN__')]/div  # Replace _CODE_ with product code and _COLUMN_ with column name."
        self._variables["locTemplate_cell_productTable_cEditQuote"] = self.__locTemplate_cell_productTable_cEditQuote
        self.__loc_text_addlDiscAmount_pEditQuote = "css=sb-field-set-table-item[item='SBQQ__AdditionalDiscountAmount__c'] div#f div"
        self._variables["loc_text_addlDiscAmount_pEditQuote"] = self.__loc_text_addlDiscAmount_pEditQuote
        self.__loc_text_quoteTotal_pEditQuote = "css=sb-field#quoteTotal div#f div"
        self._variables["loc_text_quoteTotal_pEditQuote"] = self.__loc_text_quoteTotal_pEditQuote
        self.__loc_row_product_pEditQuote = "css=div#datatable sf-le-table-row.row"
        self._variables["loc_row_product_pEditQuote"] = self.__loc_row_product_pEditQuote
        self.__locTemplate_field_date_pEditQuote = "css=sb-field-set-table-item[item='SBQQ___ITEM___c'] input#dateInput    # Replace _ITEM_ with specific date field name e.g. EndDate, StartDate."
        self._variables["locTemplate_field_date_pEditQuote"] = self.__locTemplate_field_date_pEditQuote
        self.__loc_block_groupLayout_pEditQuote = "css=#groupLayout[class=--desktop]"
        self._variables["loc_block_groupLayout_pEditQuote"] = self.__loc_block_groupLayout_pEditQuote
        self.__loc_text_emptyQuoteMsg_pEditQuote = "css=#emptyQuote"
        self._variables["loc_text_emptyQuoteMsg_pEditQuote"] = self.__loc_text_emptyQuoteMsg_pEditQuote
        self.__loc_block_editRows_pEditQuote = "css=sf-le-table-row.row"
        self._variables["loc_block_editRows_pEditQuote"] = self.__loc_block_editRows_pEditQuote
        self.__locTemplate_block_allocatedBrand_pEditQuote = "css=sf-le-table-row[data-index='__INDEX__'] div[field='Allocated_Brand__c']    # Replace __INDEX__with row number"
        self._variables["locTemplate_block_allocatedBrand_pEditQuote"] = self.__locTemplate_block_allocatedBrand_pEditQuote
        self.__locTemplate_block_allocatedBrandDropdown_pEditQuote = "css=sf-le-table-row[data-index='__INDEX__'] sb-select#picklist select#myselect    # Replace __INDEX__with row number"
        self._variables["locTemplate_block_allocatedBrandDropdown_pEditQuote"] = self.__locTemplate_block_allocatedBrandDropdown_pEditQuote
        self.__locTemplate_block_allocatedBrandOption_pEditQuote = "css=#__ID__    # Replace __ID__ with specific id of option"
        self._variables["locTemplate_block_allocatedBrandOption_pEditQuote"] = self.__locTemplate_block_allocatedBrandOption_pEditQuote
        self.__locTemplate_dropdown_specifcField_pEditQuote = "xpath=//div[./*[.='__FIELD__']]//*[contains(@id,'combobox-button')]  # Replace __FIELD__ with the name of dropdown field."
        self._variables["locTemplate_dropdown_specifcField_pEditQuote"] = self.__locTemplate_dropdown_specifcField_pEditQuote
        self.__locTemplate_block_specifcLookUpField_pEditQuote = "xpath=//lightning-lookup[.//*[.='__FIELD__']]//input    # Replace __FIELD__ with the name of lookup field."
        self._variables["locTemplate_block_specifcLookUpField_pEditQuote"] = self.__locTemplate_block_specifcLookUpField_pEditQuote
        self.__locTemplate_block_specifcLookUpDropdown_pEditQuote = "xpath=//lightning-lookup[.//*[.='__FIELD__']]//*[contains(@class,'slds-listbox ')]    # Replace __FIELD__ with the name of lookup field."
        self._variables["locTemplate_block_specifcLookUpDropdown_pEditQuote"] = self.__locTemplate_block_specifcLookUpDropdown_pEditQuote
        self.__locTemplate_block_specifcLookUpValue_pEditQuote = "xpath=//lightning-lookup[.//*[.='__FIELD__']]//*[contains(@class,'slds-listbox ')]//li//*[@title='__VALUE__']    # Replace __FIELD__ with the name of lookup field. Replace __VALUE__ with the name of lookup value."
        self._variables["locTemplate_block_specifcLookUpValue_pEditQuote"] = self.__locTemplate_block_specifcLookUpValue_pEditQuote
        self.__locTemplate_link_option_pEditQuote = "xpath=//div[contains(@id,'dropdown-element')]//*[@title='__OPTION__']  # Replace __OPTION__ with the text of option."
        self._variables["locTemplate_link_option_pEditQuote"] = self.__locTemplate_link_option_pEditQuote
        self.__locTemplate_block_dropdown_pEditQuote = "xpath=//div[.//*[.='__FIELD__'] and contains(@class,'label-inline')]//div[contains(@id,'dropdown-element')]   # Replace __FIELD__ with the name of dropdown field."
        self._variables["locTemplate_block_dropdown_pEditQuote"] = self.__locTemplate_block_dropdown_pEditQuote
        self.__locTemplate_btn_footerButton_pEditQuote = "xpath=//div[contains(@class,'detail-panel-root')]//button[@name='__BUTTON__Edit' or @name='__BUTTON__']  # Replace __BUTTON__ with the footer button name in edit quote modal."
        self._variables["locTemplate_btn_footerButton_pEditQuote"] = self.__locTemplate_btn_footerButton_pEditQuote
        self.__locTemplate_block_editField_pEditQuote = "xpath=(//div[./div[contains(.,'__NAME__')]][@id='content']//div[contains(@field,'__COLUMN__')])  #Replace __NAME__ with Product Name eg.Core Package Recurring Fee, replace __COLUMN__ with column name eg.AdditionalDiscount."
        self._variables["locTemplate_block_editField_pEditQuote"] = self.__locTemplate_block_editField_pEditQuote
        self.__loc_input_discount_editField_pEditQuote = "css=input#myinput[class*='discount']"
        self._variables["loc_input_discount_editField_pEditQuote"] = self.__loc_input_discount_editField_pEditQuote
        self.__loc_input_quantityEditField_pEditQuote = "xpath=//div[contains(@field,'Quantity')]//input   #Replace __COLUMN__ with column name eg. Quantity."
        self._variables["loc_input_quantityEditField_pEditQuote"] = self.__loc_input_quantityEditField_pEditQuote
        self.__locTemplate_block_fieldValue_pEditQuote = "xpath=(//div[contains(@field,'__COLUMN__')][.//div[contains(@class,'sf-le-table-row')]])  #Replace __COLUMN__ with column name, eg. AdditionalDiscount, Quantity and so on."
        self._variables["locTemplate_block_fieldValue_pEditQuote"] = self.__locTemplate_block_fieldValue_pEditQuote
        self.__loc_block_bundleCheckbox_pEditQuote = "xpath=//div[contains(@class,'td')]//div[contains(@class,'checkboxcontainer')][not(contains(@class,'disabled'))]"
        self._variables["loc_block_bundleCheckbox_pEditQuote"] = self.__loc_block_bundleCheckbox_pEditQuote
        self.__locTemplate_input_expirationDate_pEditQuote = "xpath=//input[@name='SBQQ__ExpirationDate__c']    # Replace _ITEM_ with specific date field name e.g. ExpirationDate, StartDate"
        self._variables["locTemplate_input_expirationDate_pEditQuote"] = self.__locTemplate_input_expirationDate_pEditQuote
        self.__locTemplate_block_chooseBox_pEditQuote = "xpath=//div[.//*[contains(.,'__LABEL__')]]//*[contains(@data-value,'__OPTION__')]"
        self._variables["locTemplate_block_chooseBox_pEditQuote"] = self.__locTemplate_block_chooseBox_pEditQuote
        self.__locTemplate_button_moveOption_pEditQuote = "xpath=//*[contains(@title,'__CHOSEN__')]    # Replace __CHOSEN__ with specific way"
        self._variables["locTemplate_button_moveOption_pEditQuote"] = self.__locTemplate_button_moveOption_pEditQuote

    def select_iframe_on_edit_quote_page(self):
        '''Select Iframe On Edit Quote Page - MIGRATED\nSelect iframe on edit quote page.'''
        self._log_keyword_start("Select Iframe On Edit Quote Page")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pEditQuote}    ${WAIT}   The iframe is not displayed on edit quote page.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pEditQuote}", "${WAIT}", "The iframe is not displayed on edit quote page.")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    2s    Select Frame    ${loc_iframe_frame_pEditQuote}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Select Frame", "${loc_iframe_frame_pEditQuote}")
        return None

    def verify_edit_quote_page_loaded(self):
        '''Verify Edit Quote Page Loaded - MIGRATED\nChecks if the Edit Quote loaded.'''
        self._log_keyword_start("Verify Edit Quote Page Loaded")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible    ${loc_text_header_pEditQuote}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_header_pEditQuote}", "${WAIT}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_quote_id_on_edit_quote_page(self):
        '''Get Quote Id On Edit Quote Page - MIGRATED\nReturns the text of quote id on Edit Quote page.\n*Returns:*\n- ${quoteId} - Text of quote id.'''
        self._log_keyword_start("Get Quote Id On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Until Element Is Visible     ${loc_text_quoteId_pEditQuote}    ${WAIT}    The quote id text is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_quoteId_pEditQuote}", "${WAIT}", "The quote id text is not visible.")
        self._log_step("${quoteId}    Get Text    ${loc_text_quoteId_pEditQuote}")
        _result = self.run_step("Get Text", "${loc_text_quoteId_pEditQuote}")
        self.set_var("quoteId", _result)
        self._log_step("Return From Keyword    ${quoteId}")
        self.run_step("Return From Keyword", "${quoteId}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_specific_date_on_edit_quote_page(self, datefield= None, date= None):
        '''Input Specific Date On Edit Quote Page - MIGRATED\nClick the date icon under specific date field on Edit Quote page.\n*Arguments:*\n- ${dateField} - The text of date field.\n- ${date} - The text of date.'''
        self._log_keyword_start("Input Specific Date On Edit Quote Page")
        self.set_var("datefield", datefield)
        self.set_var("date", date)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${date_pEditQuote}    Replace String    ${locTemplate_field_date_pEditQuote}    _ITEM_    ${dateField}")
        _result = self.run_step("Replace String", "${locTemplate_field_date_pEditQuote}", "_ITEM_", "${dateField}")
        self.set_var("date_pEditQuote", _result)
        self._log_step("Wait Shadow Element Is Visible     ${date_pEditQuote}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${date_pEditQuote}", "${WAIT}")
        self._log_step("Clear Shadow Element     ${date_pEditQuote}")
        self.run_step("Clear Shadow Element", "${date_pEditQuote}")
        self._log_step("Input Shadow Element    ${date_pEditQuote}    ${date}")
        self.run_step("Input Shadow Element", "${date_pEditQuote}", "${date}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_expiration_date_on_edit_quote_page(self, date= None):
        '''Input Expiration Date On Edit Quote Page - MIGRATED\nInput Expiration Date on Edit Quote page.\n*Arguments:*\n- ${date} - The text of date.'''
        self._log_keyword_start("Input Expiration Date On Edit Quote Page")
        self.set_var("date", date)
        self._log_step("Wait Until Element Is Visible    ${locTemplate_input_expirationDate_pEditQuote}    ${WAIT}   The date input section is not displayed on Edit Quote page.")
        self.run_step("Wait Until Element Is Visible", "${locTemplate_input_expirationDate_pEditQuote}", "${WAIT}", "The date input section is not displayed on Edit Quote page.")
        self._log_step("Input Text    ${locTemplate_input_expirationDate_pEditQuote}    ${date}")
        self.run_step("Input Text", "${locTemplate_input_expirationDate_pEditQuote}", "${date}")
        self._log_step("Press Keys    ${locTemplate_input_expirationDate_pEditQuote}   RETURN")
        self.run_step("Press Keys", "${locTemplate_input_expirationDate_pEditQuote}", "RETURN")
        return None

    def choose_a_sepecific_option_by_label_on_edit_quote_page(self, label= None, option= None):
        '''Choose A Sepecific Option By Label On Edit Quote Page - MIGRATED\nChooses a specific option by label text on the Edit Quote page.\n*Arguments:*\n- ${label} - The text of label.\n- ${option} - The text of option.'''
        self._log_keyword_start("Choose A Sepecific Option By Label On Edit Quote Page")
        self.set_var("label", label)
        self.set_var("option", option)
        self._log_step("${locator}    Set Variable    ${locTemplate_block_chooseBox_pEditQuote.replace(\"__LABEL__\",\"${label}\").replace(\"__OPTION__\",\"${option}\")}")
        _result = self.run_step("Set Variable", "${locTemplate_block_chooseBox_pEditQuote.replace(\"__LABEL__\",\"${label}\").replace(\"__OPTION__\",\"${option}\")}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}   The option '${option}' is not displayed in label '${label}' on Edit Quote page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The option '${option}' is not displayed in label '${label}' on Edit Quote page.")
        self._log_step("Click Element Using Javascript    ${locator}")
        self.run_step("Click Element Using Javascript", "${locator}")
        return None

    def move_selection_to_specific_box_on_edit_quote_page(self, label= None, option= None, chooseornot= True):
        '''Move Selection To Specific Box On Edit Quote Page - MIGRATED\nMove the selection to specific box on the Edit Quote page.\n*Arguments:*\n- ${label} - The text of label.\n- ${option} - The text of option.\n- ${chooseOrNot} - (Boolean) True if select to choose box, otherwise will be false.'''
        self._log_keyword_start("Move Selection To Specific Box On Edit Quote Page")
        self.set_var("label", label)
        self.set_var("option", option)
        self.set_var("chooseornot", chooseornot)
        self._log_step("Choose A Sepecific Option By Label On Edit Quote Page    ${label}    ${option}")
        self.run_step("Choose A Sepecific Option By Label On Edit Quote Page", "${label}", "${option}")
        self._log_step("${para}    Set Variable If    ${chooseOrNot}    Chosen    Available")
        _result = self.run_step("Set Variable If", "${chooseOrNot}", "Chosen", "Available")
        self.set_var("para", _result)
        self._log_step("${loc}    Replace String    ${locTemplate_button_moveOption_pEditQuote}    __CHOSEN__    ${para}")
        _result = self.run_step("Replace String", "${locTemplate_button_moveOption_pEditQuote}", "__CHOSEN__", "${para}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Element Is Visible    ${loc}    ${WAIT}   The option '${option}' is not displayed in label '${label}' on Edit Quote page.")
        self.run_step("Wait Until Element Is Visible", "${loc}", "${WAIT}", "The option '${option}' is not displayed in label '${label}' on Edit Quote page.")
        self._log_step("Click Element Using Javascript    ${loc}")
        self.run_step("Click Element Using Javascript", "${loc}")
        return None

    def click_header_button_by_name_on_edit_quote_page(self, txt_name= None):
        '''Click Header Button By Name On Edit Quote Page - MIGRATED\nClick the specific button in the right corner or the header on Edit Quote page.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Header Button By Name On Edit Quote Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${loc_btn_headerButton}    Replace String    ${locTemplate_btn_headerButton_pEditQuote}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_headerButton_pEditQuote}", "__NAME__", "${txt_name}")
        self.set_var("loc_btn_headerButton", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Shadow Element Is Visible     ${loc_btn_headerButton}    ${WAIT}")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Shadow Element Is Visible", "${loc_btn_headerButton}", "${WAIT}")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Click Shadow Element    ${loc_btn_headerButton}")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Click Shadow Element", "${loc_btn_headerButton}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_value_into_specific_field_on_edit_quote_page(self, name= None, value= None):
        '''Input Value Into Specific Field On Edit Quote Page - MIGRATED\nReturns the field value in quote info section.\n*Arguments:*\n- ${name} - Field name.\n- ${name} - Value to be input.'''
        self._log_keyword_start("Input Value Into Specific Field On Edit Quote Page")
        self.set_var("name", name)
        self.set_var("value", value)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${name}    Set Variable If    '${name}'=='Contract Terms'    Contract_Term__c    '${name}'=='Target Customer Amount'    SBQQ__TargetCustomerAmount__c")
        _result = self.run_step("Set Variable If", "'${name}'=='Contract Terms'", "Contract_Term__c", "'${name}'=='Target Customer Amount'", "SBQQ__TargetCustomerAmount__c")
        self.set_var("name", _result)
        self._log_step("${loc_input_quoteInfo}    Replace String    ${locTemplate_input_quoteInfo_cEditQuote}    __NAME__    ${name}")
        _result = self.run_step("Replace String", "${locTemplate_input_quoteInfo_cEditQuote}", "__NAME__", "${name}")
        self.set_var("loc_input_quoteInfo", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Shadow Element Is Visible     ${loc_input_quoteInfo}    ${WAIT}")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Shadow Element Is Visible", "${loc_input_quoteInfo}", "${WAIT}")
        self._log_step("Clear Shadow Element     ${loc_input_quoteInfo}")
        self.run_step("Clear Shadow Element", "${loc_input_quoteInfo}")
        self._log_step("Input Shadow Element    ${loc_input_quoteInfo}    ${value}")
        self.run_step("Input Shadow Element", "${loc_input_quoteInfo}", "${value}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_choose_price_book_popup_displayed_on_edit_quote_page(self, isvisible= "${True}"):
        '''Confirm Choose Price Book Popup Displayed On Edit Quote Page - MIGRATED\nChecks if the Choose Price Book popup displayed on Edit Quote page.\n*Returns:*\n- ${isVisible} - (Boolean) True we need to check the popup visible. False otherwise.'''
        self._log_keyword_start("Confirm Choose Price Book Popup Displayed On Edit Quote Page")
        self.set_var("isvisible", isvisible)
        self._log_step("Wait Until Keyword Succeeds    5m    2s    Select Iframe On Edit Quote Page")
        self.run_step("Wait Until Keyword Succeeds", "5m", "2s", "Select Iframe On Edit Quote Page")
        self._log_step("Run Keyword If    ${isVisible}    Wait Until Keyword Succeeds    5m    2s    Wait Shadow Element Is Visible    ${loc_text_popupHeader_pEditQuote}    ${WAIT}    ELSE Wait Shadow Element Is Not Visible ${loc_text_popupHeader_pEditQuote} ${WAIT}")
        self.run_step("Run Keyword If", "${isVisible}", "Wait Until Keyword Succeeds", "5m", "2s", "Wait Shadow Element Is Visible", "${loc_text_popupHeader_pEditQuote}", "${WAIT}", "ELSE Wait Shadow Element Is Not Visible ${loc_text_popupHeader_pEditQuote} ${WAIT}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_choose_price_book_dropdown_selected_option_text_on_edit_quote_page(self):
        '''Get Choose Price Book Dropdown Selected Option Text On Edit Quote Page - MIGRATED\nGet the Choose Price Book Dropdown selcted text on Edit Quote page.\n*Returns:*\n-${option}- Addl Disc Amount.'''
        self._log_keyword_start("Get Choose Price Book Dropdown Selected Option Text On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Until Keyword Succeeds    3m    ${WAIT}    Wait Shadow Element Is Visible     ${loc_block_options_choosePrice_pEditQuote}    ${WAIT}")
        self.run_step("Wait Until Keyword Succeeds", "3m", "${WAIT}", "Wait Shadow Element Is Visible", "${loc_block_options_choosePrice_pEditQuote}", "${WAIT}")
        self._log_step("${option}    Get Shadow Text    ${loc_block_options_choosePrice_pEditQuote}")
        _result = self.run_step("Get Shadow Text", "${loc_block_options_choosePrice_pEditQuote}")
        self.set_var("option", _result)
        self._log_step("${option}    Remove String Using Regexp    ${option}    \\n")
        _result = self.run_step("Remove String Using Regexp", "${option}", "\\n")
        self.set_var("option", _result)
        self._log_step("Return From Keyword    ${option.strip()}")
        self.run_step("Return From Keyword", "${option.strip()}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_save_button_on_choose_price_book_popup_on_edit_quote_page(self):
        '''Click Save Button On Choose Price Book Popup On Edit Quote Page - MIGRATED\nClicks the save button in Choose Price Book popup on Edit Quote page.'''
        self._log_keyword_start("Click Save Button On Choose Price Book Popup On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Shadow Element Is Visible     ${loc_btn_saveChoosePrice_pEditQuote}    ${WAIT}")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Shadow Element Is Visible", "${loc_btn_saveChoosePrice_pEditQuote}", "${WAIT}")
        self._log_step("Click Shadow Element    ${loc_btn_saveChoosePrice_pEditQuote}")
        self.run_step("Click Shadow Element", "${loc_btn_saveChoosePrice_pEditQuote}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_addl_disc_amount_field_is_displayed_on_edit_quote_page(self):
        '''Confirm Addl Disc Amount Field Is Displayed On Edit Quote Page - MIGRATED\nChecks if the Addl Disc Amount field displayed on Edit Quote page.'''
        self._log_keyword_start("Confirm Addl Disc Amount Field Is Displayed On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible    ${loc_text_addlDiscAmount_pEditQuote}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_addlDiscAmount_pEditQuote}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_quote_total_field_is_displayed_on_edit_quote_page(self):
        '''Confirm Quote Total Field Is Displayed On Edit Quote Page - MIGRATED\nChecks if the Quote Total field displayed on Edit Quote page.'''
        self._log_keyword_start("Confirm Quote Total Field Is Displayed On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible     ${loc_text_quoteTotal_pEditQuote}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_quoteTotal_pEditQuote}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_addl_disc_amount_value_on_edit_quote_page(self):
        '''Get Addl Disc Amount Value On Edit Quote Page - MIGRATED\nGet the Addl Disc Amount value on Edit Quote page.\n*Returns:*\n-${amount}- Addl Disc Amount.'''
        self._log_keyword_start("Get Addl Disc Amount Value On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible    ${loc_text_addlDiscAmount_pEditQuote}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_addlDiscAmount_pEditQuote}")
        self._log_step("${amount}=    Get Shadow Text    ${loc_text_addlDiscAmount_pEditQuote}")
        _result = self.run_step("Get Shadow Text", "${loc_text_addlDiscAmount_pEditQuote}")
        self.set_var("amount", _result)
        self._log_step("${amount}   Remove String   ${amount}    $")
        _result = self.run_step("Remove String", "${amount}", "$")
        self.set_var("amount", _result)
        self._log_step("Return From Keyword    ${amount}")
        self.run_step("Return From Keyword", "${amount}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_quote_total_value_on_edit_quote_page(self):
        '''Get Quote Total Value On Edit Quote Page - MIGRATED\nGet the Quote Total value on Edit Quote page.\n*Returns:*\n-${amount}- Quote Total.'''
        self._log_keyword_start("Get Quote Total Value On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible     ${loc_text_quoteTotal_pEditQuote}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_quoteTotal_pEditQuote}", "${WAIT}")
        self._log_step("${amount}=    Get Shadow Text    ${loc_text_quoteTotal_pEditQuote}")
        _result = self.run_step("Get Shadow Text", "${loc_text_quoteTotal_pEditQuote}")
        self.set_var("amount", _result)
        self._log_step("${amount}   Remove String   ${amount}    $")
        _result = self.run_step("Remove String", "${amount}", "$")
        self.set_var("amount", _result)
        self._log_step("Return From Keyword    ${amount}")
        self.run_step("Return From Keyword", "${amount}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_index_via_product_name_of_product_table_in_edit_quote(self, column= None, productname= None):
        '''Get Index Via Product Name Of Product Table In Edit Quote - MIGRATED\nReturns the given product index for given column in edit quote page.\n*Argument(s):*\n- ${productName} - The product name in the table.\n- ${column} - The table column in the table, eg, ProductName, ListPrice, NetPrice and etc.\n*Returns:*\n- ${index_string} - The given ProductName of index.'''
        self._log_keyword_start("Get Index Via Product Name Of Product Table In Edit Quote")
        self.set_var("column", column)
        self.set_var("productname", productname)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${loc_column}    Replace String    ${locTemplate_column_productTable_cEditQuote}    _COLUMN_    ${column}")
        _result = self.run_step("Replace String", "${locTemplate_column_productTable_cEditQuote}", "_COLUMN_", "${column}")
        self.set_var("loc_column", _result)
        self._log_step("Wait Shadow Element Is Visible    ${loc_row_product_pEditQuote}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_row_product_pEditQuote}")
        self._log_step("${count}    Get Shadow Element Count    ${loc_row_product_pEditQuote}")
        _result = self.run_step("Get Shadow Element Count", "${loc_row_product_pEditQuote}")
        self.set_var("count", _result)
        self._log_step("FOR       ${index}    IN RANGE    0    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "0", "${count}+1")
        self._log_step("${index_string}=    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index_string", _result)
        self._log_step("${loc}    Replace String    ${loc_column}    __INDEX__    ${index_string}")
        _result = self.run_step("Replace String", "${loc_column}", "__INDEX__", "${index_string}")
        self.set_var("loc", _result)
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Shadow Element Is Visible    ${loc}    ${WAIT}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Shadow Element Is Visible", "${loc}", "${WAIT}")
        self.set_var("isDisplayed", _result)
        self._log_step("${index}=    Run Keyword If    not ${isDisplayed}    Evaluate    ${index}+1    ELSE   Set Variable    ${index}")
        _result = self.run_step("Run Keyword If", "not ${isDisplayed}", "Evaluate", "${index}+1", "ELSE", "Set Variable", "${index}")
        self.set_var("index", _result)
        self._log_step("${index_string}    Run Keyword If    not ${isDisplayed}    Convert To String    ${index}    ELSE   Set Variable    ${index_string}")
        _result = self.run_step("Run Keyword If", "not ${isDisplayed}", "Convert To String", "${index}", "ELSE", "Set Variable", "${index_string}")
        self.set_var("index_string", _result)
        self._log_step("${loc}    Run Keyword If    not ${isDisplayed}    Replace String    ${loc_column}    __INDEX__    ${index_string}    ELSE   Set Variable    ${loc}")
        _result = self.run_step("Run Keyword If", "not ${isDisplayed}", "Replace String", "${loc_column}", "__INDEX__", "${index_string}", "ELSE", "Set Variable", "${loc}")
        self.set_var("loc", _result)
        self._log_step("Wait Shadow Element Is Visible    ${loc}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc}", "${WAIT}")
        self._log_step("Scroll To Shadow Element    ${loc}")
        self.run_step("Scroll To Shadow Element", "${loc}")
        self._log_step("${text}=  Get Shadow Text    ${loc}")
        _result = self.run_step("Get Shadow Text", "${loc}")
        self.set_var("text", _result)
        self._log_step("Run Keyword If    '${text.strip()}'=='${productName}'    Return From Keyword    ${index_string}")
        self.run_step("Run Keyword If", "'${text.strip()}'=='${productName}'", "Return From Keyword", "${index_string}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_specific_cell_value_of_product_table_by_index_in_edit_quote(self, index= None, column= None):
        '''Get Specific Cell Value Of Product Table By Index In Edit Quote - MIGRATED\nReturns the given product index for given column in edit quote page.\n*Argument(s):*\n- ${index} - The index of product.\n- ${column} - The table column in the table, eg, ProductName, ListPrice, NetPrice and etc.\n*Returns:*\n- ${cellValue} - The given column value of given product.'''
        self._log_keyword_start("Get Specific Cell Value Of Product Table By Index In Edit Quote")
        self.set_var("index", index)
        self.set_var("column", column)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${replaceStr}    Set Variable If    '${column}'=='Allocated_Brand__c'    SBQQ___COLUMN___c    _COLUMN_")
        _result = self.run_step("Set Variable If", "'${column}'=='Allocated_Brand__c'", "SBQQ___COLUMN___c", "_COLUMN_")
        self.set_var("replaceStr", _result)
        self._log_step("${loc_column}    Replace String    ${locTemplate_column_productTable_cEditQuote}    ${replaceStr}    ${column}")
        _result = self.run_step("Replace String", "${locTemplate_column_productTable_cEditQuote}", "${replaceStr}", "${column}")
        self.set_var("loc_column", _result)
        self._log_step("${loc}    Replace String    ${loc_column}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${loc_column}", "__INDEX__", "${index}")
        self.set_var("loc", _result)
        self._log_step("Wait Shadow Element Is Visible    ${loc}")
        self.run_step("Wait Shadow Element Is Visible", "${loc}")
        self._log_step("${cellValue}=  Get Shadow Text    ${loc}")
        _result = self.run_step("Get Shadow Text", "${loc}")
        self.set_var("cellValue", _result)
        self._log_step("${cellValue}    Remove String    ${cellValue}    $    ,    USD")
        _result = self.run_step("Remove String", "${cellValue}", "$", ",", "USD")
        self.set_var("cellValue", _result)
        self._log_step("Return From Keyword    ${cellValue}")
        self.run_step("Return From Keyword", "${cellValue}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_specific_cell_value_of_product_table_in_edit_quote(self, productcode= None, column= None):
        '''Get Specific Cell Value Of Product Table In Edit Quote - MIGRATED\nReturns the given column value for givne product in edit quote page.\n*Argument(s):*\n- ${productCode} - The product code in the table, eg, SOCIAL-EVG, SOCIALSERV and etc.\n- ${column} - The table column in the table, eg, ListPrice, NetPrice and etc.\n*Returns:*\n- ${cellValue} - The given column value of given product.'''
        self._log_keyword_start("Get Specific Cell Value Of Product Table In Edit Quote")
        self.set_var("productcode", productcode)
        self.set_var("column", column)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${loc_cell_productTable}    Replace String    ${locTemplate_cell_productTable_cEditQuote}    __CODE__    ${productCode}")
        _result = self.run_step("Replace String", "${locTemplate_cell_productTable_cEditQuote}", "__CODE__", "${productCode}")
        self.set_var("loc_cell_productTable", _result)
        self._log_step("${loc_cell}    Replace String    ${loc_cell_productTable}    __COLUMN__    ${column}")
        _result = self.run_step("Replace String", "${loc_cell_productTable}", "__COLUMN__", "${column}")
        self.set_var("loc_cell", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_cell}    ${WAIT}    The '${column}' value of '${productCode}' product is not visible on Edit Quote page.")
        self.run_step("Wait Until Element Is Visible", "${loc_cell}", "${WAIT}", "The '${column}' value of '${productCode}' product is not visible on Edit Quote page.")
        self._log_step("${cellValue}    Get Text    ${loc_cell}")
        _result = self.run_step("Get Text", "${loc_cell}")
        self.set_var("cellValue", _result)
        self._log_step("${cellValue}    Remove String    ${cellValue}    $    ,    USD")
        _result = self.run_step("Remove String", "${cellValue}", "$", ",", "USD")
        self.set_var("cellValue", _result)
        self._log_step("Return From Keyword    ${cellValue}")
        self.run_step("Return From Keyword", "${cellValue}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_empty_quote_msg_on_edit_quote_page(self):
        '''Get Empty Quote Msg On Edit Quote Page - MIGRATED\nGet the empty quote message on Edit Quote page.\n*Returns:*\n- ${message} - The empty quote message.'''
        self._log_keyword_start("Get Empty Quote Msg On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${message}    Get Shadow Text    ${loc_text_emptyQuoteMsg_pEditQuote}")
        _result = self.run_step("Get Shadow Text", "${loc_text_emptyQuoteMsg_pEditQuote}")
        self.set_var("message", _result)
        self._log_step("Return From Keyword    ${message}")
        self.run_step("Return From Keyword", "${message}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def is_empty_quote_msg_displayed_on_edit_quote_page(self, visible= True):
        '''Is Empty Quote Msg Displayed On Edit Quote Page - MIGRATED\nReturns a boolean indicating whether the empty quote message is displayed on Edit Quote page or not.\n*Argument(s):*\n- ${visible} - (Boolean) True to verify the message visible. False otherwise.\n*Returns:*\n- ${isDisplayed} - (Boolean) True if the empty quote message is displayed. False otherwise.'''
        self._log_keyword_start("Is Empty Quote Msg Displayed On Edit Quote Page")
        self.set_var("visible", visible)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Run Keyword If    ${visible}    Wait Until Element Is Visible     ${loc_text_emptyQuoteMsg_pEditQuote}    ${WAIT}   The empty quote message is not displayed on Edit Quote page.    ELSE Wait Until Element Is Not Visible ${loc_text_emptyQuoteMsg_pEditQuote} ${WAIT} The empty quote message is still displayed on Edit Quote page.")
        _result = self.run_step("Run Keyword And Return Status", "Run Keyword If", "${visible}", "Wait Until Element Is Visible", "${loc_text_emptyQuoteMsg_pEditQuote}", "${WAIT}", "The empty quote message is not displayed on Edit Quote page.", "ELSE Wait Until Element Is Not Visible ${loc_text_emptyQuoteMsg_pEditQuote} ${WAIT} The empty quote message is still displayed on Edit Quote page.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_count_of_selected_products_on_edit_quote_page(self):
        '''Get Count Of Selected Products On Edit Quote Page - MIGRATED\nReturns the count of selected products on Edit Quote page.\n*Returns:*\n- ${count} - The count of selected products.'''
        self._log_keyword_start("Get Count Of Selected Products On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Shadow Element Is Visible     ${loc_row_product_pEditQuote}    ${WAIT}    #There is no product displayed on Edit Quote page.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Shadow Element Is Visible", "${loc_row_product_pEditQuote}", "${WAIT}", "#There is no product displayed on Edit Quote page.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If   not ${isVisible}    0")
        self.run_step("Return From Keyword If", "not ${isVisible}", "0")
        self._log_step("sleep   30s     #added wait to let the products list load")
        self.run_step("sleep", "30s", "#added wait to let the products list load")
        self._log_step("${count}    Get Shadow Element Count    ${loc_row_product_pEditQuote}")
        _result = self.run_step("Get Shadow Element Count", "${loc_row_product_pEditQuote}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_count_of_rows_on_edit_quote_page(self):
        '''Get Count Of Rows On Edit Quote Page - MIGRATED\nReturns the number of rows on the Edit Quote page.\n*Returns:*\n- ${count} - The number of rows count.'''
        self._log_keyword_start("Get Count Of Rows On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible     ${loc_block_editRows_pEditQuote}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_block_editRows_pEditQuote}", "${WAIT}")
        self._log_step("${count}    Get Shadow Element Count    ${loc_block_editRows_pEditQuote}")
        _result = self.run_step("Get Shadow Element Count", "${loc_block_editRows_pEditQuote}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_allocated_brand_by_index_in_dropdown_on_edit_quote_page(self, index= 0, optionid= "WebMD"):
        '''Select Allocated Brand By Index In Dropdown On Edit Quote Page - MIGRATED\nSelects allocated brand by index in dropdown on the Edit Quote page.\n*Arguments:*\n- ${index} - The index of the row.\n- ${optionId} - The id of the option.'''
        self._log_keyword_start("Select Allocated Brand By Index In Dropdown On Edit Quote Page")
        self.set_var("index", index)
        self.set_var("optionid", optionid)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${loc_block_allocatedBrand}    Replace String    ${locTemplate_block_allocatedBrand_pEditQuote}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_block_allocatedBrand_pEditQuote}", "__INDEX__", "${index}")
        self.set_var("loc_block_allocatedBrand", _result)
        self._log_step("Wait Shadow Element Is Visible     ${loc_block_allocatedBrand}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_block_allocatedBrand}", "${WAIT}")
        self._log_step("Scroll To Shadow Element    ${loc_block_allocatedBrand}")
        self.run_step("Scroll To Shadow Element", "${loc_block_allocatedBrand}")
        self._log_step("${bool}    Run Keyword And Return Status    Click Shadow Element    ${loc_block_allocatedBrand}")
        _result = self.run_step("Run Keyword And Return Status", "Click Shadow Element", "${loc_block_allocatedBrand}")
        self.set_var("bool", _result)
        self._log_step("## added click quoteTotal field to avoid the interception of the locator ${loc_block_allocatedBrand}")
        self._log_step("Run Keyword Unless     ${bool}    Run Keywords      Click Shadow Element    ${loc_text_quoteTotal_pEditQuote}    AND Click Shadow Element ${loc_block_allocatedBrand}")
        self.run_step("Run Keyword Unless", "${bool}", "Run Keywords", "Click Shadow Element", "${loc_text_quoteTotal_pEditQuote}", "AND Click Shadow Element ${loc_block_allocatedBrand}")
        self._log_step("Click Shadow Element    ${loc_block_allocatedBrand}")
        self.run_step("Click Shadow Element", "${loc_block_allocatedBrand}")
        self._log_step("${loc_block_allocatedBrandDropdown}    Replace String    ${locTemplate_block_allocatedBrandDropdown_pEditQuote}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_block_allocatedBrandDropdown_pEditQuote}", "__INDEX__", "${index}")
        self.set_var("loc_block_allocatedBrandDropdown", _result)
        self._log_step("Wait Shadow Element Is Visible     ${loc_block_allocatedBrandDropdown}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_block_allocatedBrandDropdown}", "${WAIT}")
        self._log_step("Click Shadow Element    ${loc_block_allocatedBrandDropdown}")
        self.run_step("Click Shadow Element", "${loc_block_allocatedBrandDropdown}")
        self._log_step("${loc_block_allocatedBrandOption}    Replace String    ${locTemplate_block_allocatedBrandOption_pEditQuote}    __ID__    ${optionId}")
        _result = self.run_step("Replace String", "${locTemplate_block_allocatedBrandOption_pEditQuote}", "__ID__", "${optionId}")
        self.set_var("loc_block_allocatedBrandOption", _result)
        self._log_step("Select Dropdown Shadow Element    ${loc_block_allocatedBrandDropdown}    ${loc_block_allocatedBrandOption}")
        self.run_step("Select Dropdown Shadow Element", "${loc_block_allocatedBrandDropdown}", "${loc_block_allocatedBrandOption}")
        self._log_step("Click Shadow Element    ${loc_block_allocatedBrandDropdown}")
        self.run_step("Click Shadow Element", "${loc_block_allocatedBrandDropdown}")
        self._log_step("${loc_input_quoteInfo}    Replace String    ${locTemplate_input_quoteInfo_cEditQuote}    __NAME__    Contract_Term__c")
        _result = self.run_step("Replace String", "${locTemplate_input_quoteInfo_cEditQuote}", "__NAME__", "Contract_Term__c")
        self.set_var("loc_input_quoteInfo", _result)
        self._log_step("Scroll To Shadow Element    ${loc_input_quoteInfo}")
        self.run_step("Scroll To Shadow Element", "${loc_input_quoteInfo}")
        self._log_step("Click Shadow Element    ${loc_input_quoteInfo}")
        self.run_step("Click Shadow Element", "${loc_input_quoteInfo}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        self._log_step("# Edit Quote Modal")
        return None

    def click_dropdwon_field_by_name_on_edit_quote_page(self, txt_dropdown= None):
        '''Click Dropdwon Field By Name On Edit Quote Page - MIGRATED\nClick the dropdown field by given name in edit quote modal.\n*Argument(s):*\n- ${txt_dropdown} - Text of dropdown name.'''
        self._log_keyword_start("Click Dropdwon Field By Name On Edit Quote Page")
        self.set_var("txt_dropdown", txt_dropdown)
        self._log_step("${dropdown_specifcField_pEditQuote}    Replace String    ${locTemplate_dropdown_specifcField_pEditQuote}    __FIELD__    ${txt_dropdown}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcField_pEditQuote}", "__FIELD__", "${txt_dropdown}")
        self.set_var("dropdown_specifcField_pEditQuote", _result)
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Page Contains Element     ${dropdown_specifcField_pEditQuote}    ${WAIT}    The '${txt_dropdown}' dropdown is not visible in edit quote modal.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Page Contains Element", "${dropdown_specifcField_pEditQuote}", "${WAIT}", "The '${txt_dropdown}' dropdown is not visible in edit quote modal.")
        self._log_step("Scroll To Element    ${dropdown_specifcField_pEditQuote}    top")
        self.run_step("Scroll To Element", "${dropdown_specifcField_pEditQuote}", "top")
        self._log_step("Click Element Using Javascript    ${dropdown_specifcField_pEditQuote}")
        self.run_step("Click Element Using Javascript", "${dropdown_specifcField_pEditQuote}")
        self._log_step("${dropdownExpanded}    Run Keyword And Return Status    Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${locTemplate_block_dropdown_pEditQuote.replace('__FIELD__','${txt_dropdown}')}    ${WAIT}    The dropdown option block is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${locTemplate_block_dropdown_pEditQuote.replace('__FIELD__','${txt_dropdown}')}", "${WAIT}", "The dropdown option block is not visible.")
        self.set_var("dropdownExpanded", _result)
        self._log_step("Run Keyword If    not ${dropdownExpanded}    Run Keywords    Scroll To Element    ${dropdown_specifcField_pEditQuote}    false    AND Click Element Using Javascript ${dropdown_specifcField_pEditQuote}")
        self.run_step("Run Keyword If", "not ${dropdownExpanded}", "Run Keywords", "Scroll To Element", "${dropdown_specifcField_pEditQuote}", "false", "AND Click Element Using Javascript ${dropdown_specifcField_pEditQuote}")
        return None

    def click_look_up_field_by_name_on_edit_quote_page(self, txt_field= None):
        '''Click Look Up Field By Name On Edit Quote Page - MIGRATED\nClick the look up field by given name in edit modal.\n*Argument(s):*\n- ${txt_field} - Text of look up name.'''
        self._log_keyword_start("Click Look Up Field By Name On Edit Quote Page")
        self.set_var("txt_field", txt_field)
        self._log_step("${loc_block_specifcLookUpField}    Replace String    ${locTemplate_block_specifcLookUpField_pEditQuote}    __FIELD__    ${txt_field}")
        _result = self.run_step("Replace String", "${locTemplate_block_specifcLookUpField_pEditQuote}", "__FIELD__", "${txt_field}")
        self.set_var("loc_block_specifcLookUpField", _result)
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Page Contains Element     ${loc_block_specifcLookUpField}    ${WAIT}    The '${txt_field}' field is not visible in edit quote modal.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Page Contains Element", "${loc_block_specifcLookUpField}", "${WAIT}", "The '${txt_field}' field is not visible in edit quote modal.")
        self._log_step("Scroll To Element    ${loc_block_specifcLookUpField}    top")
        self.run_step("Scroll To Element", "${loc_block_specifcLookUpField}", "top")
        self._log_step("Click Element Using Javascript    ${loc_block_specifcLookUpField}")
        self.run_step("Click Element Using Javascript", "${loc_block_specifcLookUpField}")
        self._log_step("${dropdownExpanded}    Run Keyword And Return Status    Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${locTemplate_block_specifcLookUpDropdown_pEditQuote.replace('__FIELD__','${txt_field}')}    ${WAIT}    The look up option block is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${locTemplate_block_specifcLookUpDropdown_pEditQuote.replace('__FIELD__','${txt_field}')}", "${WAIT}", "The look up option block is not visible.")
        self.set_var("dropdownExpanded", _result)
        self._log_step("Run Keyword If    not ${dropdownExpanded}    Run Keywords    Scroll To Element    ${loc_block_specifcLookUpField}    false    AND Click Element Using Javascript ${loc_block_specifcLookUpField}")
        self.run_step("Run Keyword If", "not ${dropdownExpanded}", "Run Keywords", "Scroll To Element", "${loc_block_specifcLookUpField}", "false", "AND Click Element Using Javascript ${loc_block_specifcLookUpField}")
        return None

    def select_option_by_name_on_edit_quote_page(self, txt_option= None):
        '''Select Option By Name On Edit Quote Page - MIGRATED\nSelect the option of dropdown field by given name in edit quote modal.\n*Argument(s):*\n- ${txt_option} - Text of dropdown name.'''
        self._log_keyword_start("Select Option By Name On Edit Quote Page")
        self.set_var("txt_option", txt_option)
        self._log_step("${link_option_pEditQuote}    Replace String    ${locTemplate_link_option_pEditQuote}    __OPTION__    ${txt_option}")
        _result = self.run_step("Replace String", "${locTemplate_link_option_pEditQuote}", "__OPTION__", "${txt_option}")
        self.set_var("link_option_pEditQuote", _result)
        self._log_step("Wait Until Keyword Succeeds    6m    2s    Wait Until Page Contains Element     ${link_option_pEditQuote}    ${WAIT}    The '${txt_option}' option is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "6m", "2s", "Wait Until Page Contains Element", "${link_option_pEditQuote}", "${WAIT}", "The '${txt_option}' option is not visible.")
        self._log_step("Scroll To Element    ${link_option_pEditQuote}")
        self.run_step("Scroll To Element", "${link_option_pEditQuote}")
        self._log_step("Click Element Using Javascript    ${link_option_pEditQuote}")
        self.run_step("Click Element Using Javascript", "${link_option_pEditQuote}")
        self._log_step("Sleep    2s  # Wait for option selected successfully")
        self.run_step("Sleep", "2s", "# Wait for option selected successfully")
        return None

    def select_look_up_option_by_name_on_edit_quote_page(self, txt_field= None, txt_option= None):
        '''Select Look Up Option By Name On Edit Quote Page - MIGRATED\nSelect the look up option of dropdown field by given name in edit quote modal.\n*Argument(s):*\n- ${txt_field} - Text of look up name.\n- ${txt_option} - Text of dropdown name.'''
        self._log_keyword_start("Select Look Up Option By Name On Edit Quote Page")
        self.set_var("txt_field", txt_field)
        self.set_var("txt_option", txt_option)
        self._log_step("${loc_block_specifcLookUpValue}    Replace String    ${locTemplate_block_specifcLookUpValue_pEditQuote.replace('__FIELD__','${txt_field}')}    __VALUE__    ${txt_option}")
        _result = self.run_step("Replace String", "${locTemplate_block_specifcLookUpValue_pEditQuote.replace('__FIELD__','${txt_field}')}", "__VALUE__", "${txt_option}")
        self.set_var("loc_block_specifcLookUpValue", _result)
        self._log_step("Wait Until Keyword Succeeds    6m    2s    Wait Until Page Contains Element     ${loc_block_specifcLookUpValue}    ${WAIT}    The '${txt_option}' option is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "6m", "2s", "Wait Until Page Contains Element", "${loc_block_specifcLookUpValue}", "${WAIT}", "The '${txt_option}' option is not visible.")
        self._log_step("Scroll To Element    ${loc_block_specifcLookUpValue}")
        self.run_step("Scroll To Element", "${loc_block_specifcLookUpValue}")
        self._log_step("Click Element Using Javascript    ${loc_block_specifcLookUpValue}")
        self.run_step("Click Element Using Javascript", "${loc_block_specifcLookUpValue}")
        self._log_step("Sleep    2s  # Wait for option selected successfully")
        self.run_step("Sleep", "2s", "# Wait for option selected successfully")
        return None

    def click_footer_button_by_name_on_edit_quote_page(self, txt_button= None):
        '''Click Footer Button By Name On Edit Quote Page - MIGRATED\nClicks on given footer button in edit quote modal.\n*Argument(s):*\n- ${txt_button} - Text of footer button name.'''
        self._log_keyword_start("Click Footer Button By Name On Edit Quote Page")
        self.set_var("txt_button", txt_button)
        self._log_step("${btn_footerButton_pEditQuote}    Replace String    ${locTemplate_btn_footerButton_pEditQuote}    __BUTTON__    ${txt_button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_footerButton_pEditQuote}", "__BUTTON__", "${txt_button}")
        self.set_var("btn_footerButton_pEditQuote", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Wait Until Element Is Visible     ${btn_footerButton_pEditQuote}    ${WAIT}    The '${txt_button}' button is not visible in edit quote modal.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Wait Until Element Is Visible", "${btn_footerButton_pEditQuote}", "${WAIT}", "The '${txt_button}' button is not visible in edit quote modal.")
        self._log_step("Click Element Using Javascript    ${btn_footerButton_pEditQuote}")
        self.run_step("Click Element Using Javascript", "${btn_footerButton_pEditQuote}")
        return None

    def click_field_for_specific_product_name_to_edit_on_edit_quote_page(self, productname= None, editcolumn= None, index= 1):
        '''Click Field For Specific Product Name To Edit On Edit Quote Page - MIGRATED\nReturns the given column value for given product name on edit quote page.\n*Argument(s):*\n- ${productName} - The product name in the table, eg, Core Package Setup, Core Package Recurring Fee and etc.\n- ${editColumn} - The table edit column in the table, eg, quantity, AdditionalDiscount and etc.'''
        self._log_keyword_start("Click Field For Specific Product Name To Edit On Edit Quote Page")
        self.set_var("productname", productname)
        self.set_var("editcolumn", editcolumn)
        self.set_var("index", index)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${block_editField_pEditQuote}    Replace String    ${locTemplate_block_editField_pEditQuote}\\[${index}]    __NAME__    ${productName}")
        _result = self.run_step("Replace String", "${locTemplate_block_editField_pEditQuote}\\[${index}]", "__NAME__", "${productName}")
        self.set_var("block_editField_pEditQuote", _result)
        self._log_step("${locator}    Replace String    ${block_editField_pEditQuote}    __COLUMN__    ${editColumn}")
        _result = self.run_step("Replace String", "${block_editField_pEditQuote}", "__COLUMN__", "${editColumn}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Element Should Be Visible    ${locator}   The '${editColumn}' field of '${productName}' product name is not visible on Edit Quote page.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Element Should Be Visible", "${locator}", "The '${editColumn}' field of '${productName}' product name is not visible on Edit Quote page.")
        self._log_step("Scroll To ELement    ${locator}")
        self.run_step("Scroll To ELement", "${locator}")
        self._log_step("Click Element   ${locator}")
        self.run_step("Click Element", "${locator}")
        self._log_step("Wait Until Element Is Visible     ${locator}//span    ${WAIT}    The edit field of is not visible on Edit Quote page.")
        self.run_step("Wait Until Element Is Visible", "${locator}//span", "${WAIT}", "The edit field of is not visible on Edit Quote page.")
        self._log_step("Click Element Using Javascript   ${locator}//span")
        self.run_step("Click Element Using Javascript", "${locator}//span")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_field_for_specific_product_name_to_edit_by_index_on_edit_quote_page(self, index= None, editcolumn= None):
        '''Click Field For Specific Product Name To Edit By Index On Edit Quote Page - MIGRATED\nClick the given index value for given product name on edit quote page.\n*Argument(s):*\n- ${index} - The index of product.\n- ${editColumn} - The table edit column in the table, eg, quantity, AdditionalDiscount and etc.'''
        self._log_keyword_start("Click Field For Specific Product Name To Edit By Index On Edit Quote Page")
        self.set_var("index", index)
        self.set_var("editcolumn", editcolumn)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${loc_column}    Replace String    ${locTemplate_column_productTable_cEditQuote}    _COLUMN_    ${editColumn}")
        _result = self.run_step("Replace String", "${locTemplate_column_productTable_cEditQuote}", "_COLUMN_", "${editColumn}")
        self.set_var("loc_column", _result)
        self._log_step("${loc}    Replace String    ${loc_column}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${loc_column}", "__INDEX__", "${index}")
        self.set_var("loc", _result)
        self._log_step("Wait Shadow Element Is Visible    ${loc}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc}", "${WAIT}")
        self._log_step("Scroll To Shadow Element    ${loc}")
        self.run_step("Scroll To Shadow Element", "${loc}")
        self._log_step("Click Shadow Element    ${loc}")
        self.run_step("Click Shadow Element", "${loc}")
        self._log_step("Wait Shadow Element Is Visible    ${loc} span    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc} span", "${WAIT}")
        self._log_step("Click Shadow Element    ${loc} span")
        self.run_step("Click Shadow Element", "${loc} span")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_discount_amount_under_additional_discount_row_on_edit_quote_page(self, discountamount= None):
        '''Input Discount Amount Under Additional Discount Row On Edit Quote Page - MIGRATED\nInputs discount amount under Additional Discount row.\n*Argument(s):*\n- ${discountAmount} - The discount amount to input.'''
        self._log_keyword_start("Input Discount Amount Under Additional Discount Row On Edit Quote Page")
        self.set_var("discountamount", discountamount)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Shadow Element Is Visible     ${loc_input_discount_editField_pEditQuote}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_input_discount_editField_pEditQuote}", "${WAIT}")
        self._log_step("Delete All Shadow Element Text    ${loc_input_discount_editField_pEditQuote}")
        self.run_step("Delete All Shadow Element Text", "${loc_input_discount_editField_pEditQuote}")
        self._log_step("Input Shadow Element      ${loc_input_discount_editField_pEditQuote}    ${discountAmount}")
        self.run_step("Input Shadow Element", "${loc_input_discount_editField_pEditQuote}", "${discountAmount}")
        self._log_step("Press Key Shadow Element    ${loc_input_discount_editField_pEditQuote}")
        self.run_step("Press Key Shadow Element", "${loc_input_discount_editField_pEditQuote}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def clear_value_of_quantity_field_on_edit_quote_page(self):
        '''Clear Value Of Quantity Field On Edit Quote Page - MIGRATED\nClears value in Quantity field on edit quote page.'''
        self._log_keyword_start("Clear Value Of Quantity Field On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Element Should Be Visible   ${loc_input_quantityEditField_pEditQuote}   The Quantity edit field is not visible after clicking.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Element Should Be Visible", "${loc_input_quantityEditField_pEditQuote}", "The Quantity edit field is not visible after clicking.")
        self._log_step("Press Keys    ${loc_input_quantityEditField_pEditQuote}   0.00")
        self.run_step("Press Keys", "${loc_input_quantityEditField_pEditQuote}", "0.00")
        self._log_step("Press Keys    ${loc_input_quantityEditField_pEditQuote}    RETURN")
        self.run_step("Press Keys", "${loc_input_quantityEditField_pEditQuote}", "RETURN")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_specific_field_value_by_index_on_edit_quote_page(self, column= None, index= None):
        '''Get Specific Field Value By Index On Edit Quote Page - MIGRATED\nReturns the field value on edit quote page.\n*Arguments:*\n- ${column} - The column name, eg. Quantity, AdditionalDiscount and so on.\n- ${index} - The index of specific field.\n*Returns:*\n- ${value} - Field value.'''
        self._log_keyword_start("Get Specific Field Value By Index On Edit Quote Page")
        self.set_var("column", column)
        self.set_var("index", index)
        self._log_step("${block_fieldValue_pEditQuote}     Replace String    ${locTemplate_block_fieldValue_pEditQuote}\\[${index}]   __COLUMN__    ${column}")
        _result = self.run_step("Replace String", "${locTemplate_block_fieldValue_pEditQuote}\\[${index}]", "__COLUMN__", "${column}")
        self.set_var("block_fieldValue_pEditQuote", _result)
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("Wait Until Element Is Visible     ${block_fieldValue_pEditQuote}   40s    The '${column}' field is not visible in '${index}' on Edit Quote page.")
        self.run_step("Wait Until Element Is Visible", "${block_fieldValue_pEditQuote}", "40s", "The '${column}' field is not visible in '${index}' on Edit Quote page.")
        self._log_step("${value}    Get Text    ${block_fieldValue_pEditQuote}")
        _result = self.run_step("Get Text", "${block_fieldValue_pEditQuote}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_count_of_bundle_products_displayed_on_edit_quote_page(self):
        '''Get Count Of Bundle Products Displayed On Edit Quote Page - MIGRATED\nReturns the count of the Bundle Products displayed on Edit Quote page.\n*Returns:*\n- ${count} - The count of the Bundle Products displayed.'''
        self._log_keyword_start("Get Count Of Bundle Products Displayed On Edit Quote Page")
        self._log_step("Select Iframe On Edit Quote Page")
        self.run_step("Select Iframe On Edit Quote Page")
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_block_bundleCheckbox_pEditQuote}    ${WAIT}    There is no bundle products displayed on Edit Quote page.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_block_bundleCheckbox_pEditQuote}", "${WAIT}", "There is no bundle products displayed on Edit Quote page.")
        self.set_var("isVisible", _result)
        self._log_step("${count}    Get Element Count     ${loc_block_bundleCheckbox_pEditQuote}")
        _result = self.run_step("Get Element Count", "${loc_block_bundleCheckbox_pEditQuote}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def confirm_all_products_quantity_is_zero_on_edit_quote_page(self):
        '''Confirm All Products Quantity Is Zero On Edit Quote Page - MIGRATED\nVerify whether the all products quantity field is 0 after editing.'''
        self._log_keyword_start("Confirm All Products Quantity Is Zero On Edit Quote Page")
        self._log_step("${count}   Get Count Of Selected Products On Edit Quote Page")
        _result = self.run_step("Get Count Of Selected Products On Edit Quote Page")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${value}   Get Specific Field Value By Index On Edit Quote Page   Quantity   ${index}")
        _result = self.run_step("Get Specific Field Value By Index On Edit Quote Page", "Quantity", "${index}")
        self.set_var("value", _result)
        self._log_step("Should Be Equal As Strings    ${value}   0.00    The quantity field is not 0.00 as expected on Edit Quote page.")
        self.run_step("Should Be Equal As Strings", "${value}", "0.00", "The quantity field is not 0.00 as expected on Edit Quote page.")
        self._log_step("END")
        self.run_step("END")
        return None
