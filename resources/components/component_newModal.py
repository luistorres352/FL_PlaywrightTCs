from library.robot_resource_base import RobotResourceBase


class ComponentNewModal(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_input_specificField_cNewModal = "xpath=//*[contains(@class,'form-element') or contains(@class,'uiInput')][./label[contains(.,'__NAME__')]]//input | //lightning-input[contains(@class,'form-element') or contains(@class,'uiInput')][.//label[contains(.,'__NAME__')]]//input   # Replace __NAME__ with field name."
        self._variables["locTemplate_input_specificField_cNewModal"] = self.__locTemplate_input_specificField_cNewModal
        self.__loc_input_accountField_cNewModal = "xpath=//*[contains(@class,'form-element') or contains(@class,'uiInput')][./label[text()='Account']]//input"
        self._variables["loc_input_accountField_cNewModal"] = self.__loc_input_accountField_cNewModal
        self.__loc_input_phoneField_cNewModal = "xpath=(//lightning-input[contains(@class,'form-element') or contains(@class,'uiInput')][.//label[contains(.,'Phone')]]//input)[1]"
        self._variables["loc_input_phoneField_cNewModal"] = self.__loc_input_phoneField_cNewModal
        self.__locTemplate_option_specificValueInAutoSuggestion_cNewModal = "xpath=//*[contains(@class,'form-element') or contains(@class,'uiInput')][./label[contains(.,'__NAME__')]]//div[contains(@id,'dropdown-element')]//span[.='__OPTION__']    # Replace __NAME__ with field name and __OPTION__ with option value."
        self._variables["locTemplate_option_specificValueInAutoSuggestion_cNewModal"] = self.__locTemplate_option_specificValueInAutoSuggestion_cNewModal
        self.__loc_text_email_cNewModal = "xpath=//*[contains(@class,'slds-form-element') or contains(@class,'uiInput')]//div[./*[.='Email' or .='*Email']]//input[contains(@name,'Email') or @inputmode='email']"
        self._variables["loc_text_email_cNewModal"] = self.__loc_text_email_cNewModal
        self.__locTemplate_textarea_specificField_cNewModal = "xpath=//*[contains(@class,'form-element') or contains(@class,'uiInput')][./label[contains(.,'__NAME__')]]//textarea    # Replace __NAME__ with field name."
        self._variables["locTemplate_textarea_specificField_cNewModal"] = self.__locTemplate_textarea_specificField_cNewModal
        self.__locTemplate_block_modal_cNewModal = "xpath=//div[contains(@class,'modal-header') or contains(@class,'modal-container')]//*[contains(text(),'__NAME__')]    # Replace __NAME__ with modal name."
        self._variables["locTemplate_block_modal_cNewModal"] = self.__locTemplate_block_modal_cNewModal
        self.__locTemplate_link_option_cNewModal = "xpath=//div[contains(@class,'select-options') or contains(@class,'slds-dropdown')][contains(@class,'visible') or contains(@class,'slds-is-open')]//*[contains(@title,'__NAME__')][not(contains(@title,'Evergreen'))][not(contains(@title,'Show All'))]    # Replace __NAME__ with dropdown name."
        self._variables["locTemplate_link_option_cNewModal"] = self.__locTemplate_link_option_cNewModal
        self.__loc_link_dropdownOption_cNewModal = "xpath=(//div[contains(@class,'select-options') and contains(@class,'visible')]//a)"
        self._variables["loc_link_dropdownOption_cNewModal"] = self.__loc_link_dropdownOption_cNewModal
        self.__locTemplate_dropdown_specifcField_cNewModal = "xpath=//*[.//*[text()='__NAME__'] and contains(@class,'form-element')]//a[@class='select'] | //*[.//*[text()='__NAME__'] and contains(@class,'slds-form-element')]//button[contains(@role,'combobox')] | //*[.//*[text()='__NAME__'] and contains(@class,'form-element')]//a[contains(@class,'datePicker-openIcon display')]     # Replace __NAME__ with dropdown name."
        self._variables["locTemplate_dropdown_specifcField_cNewModal"] = self.__locTemplate_dropdown_specifcField_cNewModal
        self.__locTemplate_btn_specifcBtn_cNewModal = "xpath=//*[     contains(@class, 'slds-button-group-row')      or contains(@class, 'slds-modal__footer')      or contains(@class, 'inlineFooter')      or contains(@class, 'buttons')      or contains(@class, 'button-container')      or contains(@class, 'forceRecordEditActions') ]//*[self::button or self::a][.//text()[normalize-space()='__NAME__']]    # Replace __NAME__ with button name on popup, eg. Cancel, Save & New and so on.."
        self._variables["locTemplate_btn_specifcBtn_cNewModal"] = self.__locTemplate_btn_specifcBtn_cNewModal
        self.__locTemplate_link_lookupOption_cNewModal = "xpath=(//label[contains(.,'__NAME__')]/../div//ul[contains(@class,'lookup__list')]/li[not(contains(@class,'invisible'))])    # Replace __NAME__ with the specific field name, eg.Primary Campaign Source, Partner and so on."
        self._variables["locTemplate_link_lookupOption_cNewModal"] = self.__locTemplate_link_lookupOption_cNewModal
        self.__loc_block_today_cNewModal = "css=td.slds-is-today"
        self._variables["loc_block_today_cNewModal"] = self.__loc_block_today_cNewModal
        self.__locTemplate_block_date_cNewModal = "xpath=//*[contains(@class,'visible') or contains(@class,'open')]//td[contains(.,'__DATE__') or @data-datevalue='__DATE__']    # Replace__DATE__with the specific date number."
        self._variables["locTemplate_block_date_cNewModal"] = self.__locTemplate_block_date_cNewModal
        self.__locTemplate_block_fieldValue_cNewModal = "xpath=//div[./label//span[.='__NAME__']]//span[@class='pillText']    # Replace __NAME__ with field name."
        self._variables["locTemplate_block_fieldValue_cNewModal"] = self.__locTemplate_block_fieldValue_cNewModal
        self.__loc_block_dropdown_cNewModal = "xpath=//div[contains(@class,'visible positioned')]//div[@class='select-options']"
        self._variables["loc_block_dropdown_cNewModal"] = self.__loc_block_dropdown_cNewModal
        self.__loc_block_dateSelection_cNewModal = "xpath=//div[contains(@class,'uiDatePicker') and contains(@class,'visible')]"
        self._variables["loc_block_dateSelection_cNewModal"] = self.__loc_block_dateSelection_cNewModal
        self.__locTemplate_input_checkBox_cNewModal = "xpath=//div[contains(@class,'isModal active')]//div[./label[contains(.,'__NAME__')]]/input | //div[contains(@class,'isModal active')]//input[contains(@name,'__NAME__')]   # Replace __NAME__ with input field name."
        self._variables["locTemplate_input_checkBox_cNewModal"] = self.__locTemplate_input_checkBox_cNewModal
        self.__locTemplate_icon_specificFieldClose_cNewModal = "xpath=//span[.//label[contains(.,'__NAME__')]]//button[@title='Clear Selection']    # Replace __NAME__ with field name."
        self._variables["locTemplate_icon_specificFieldClose_cNewModal"] = self.__locTemplate_icon_specificFieldClose_cNewModal
        self.__locTemplate_checkbox_fieldName_cNewModal = "xpath=//div[contains(@class,'modal-header') or contains(@class,'modal-container')]//div[contains(@class,'slds-grid')][.//label[contains(.,'__NAME__')]]//input[@type='checkbox']    # Replace __NAME__ with field name."
        self._variables["locTemplate_checkbox_fieldName_cNewModal"] = self.__locTemplate_checkbox_fieldName_cNewModal
        self.__locTemplate_input_date_cNewModal = "xpath=//fieldset[./*[contains(.,'__NAME__')]]//div[./label[contains(.,'Date')]]//input[@class='slds-input']    # Replace __NAME__ with input field name."
        self._variables["locTemplate_input_date_cNewModal"] = self.__locTemplate_input_date_cNewModal
        self.__locTemplate_txt_date_cNewModal = "xpath=//td[@lightning-calendar_calendar][@data-value='__DATE__']//span    # Replace __DATE__ with the specific date."
        self._variables["locTemplate_txt_date_cNewModal"] = self.__locTemplate_txt_date_cNewModal
        self.__locTemplate_block_readOnlyFieldValue_cNewModal = "xpath=//div[contains(@class,'readonly')][.//span[text()='__TEXT__']]//span[contains(@class,'uiOutputText')]   # Replace __TEXT__ with label of read only section, eg. Opportunity Owner."
        self._variables["locTemplate_block_readOnlyFieldValue_cNewModal"] = self.__locTemplate_block_readOnlyFieldValue_cNewModal
        self.__loc_btn_closeIcon_cNewModal = "xpath=//button[@title='Close this window']"
        self._variables["loc_btn_closeIcon_cNewModal"] = self.__loc_btn_closeIcon_cNewModal
        self.__loc_block_duplicateMsg_cNewModal = "xpath=//div[contains(@class,'slds-popover_warning')]//h2"
        self._variables["loc_block_duplicateMsg_cNewModal"] = self.__loc_block_duplicateMsg_cNewModal
        self.__locTemplate_text_alertMsg_cNewModal = "xpath=//*[contains(@role,'alert')]//*[contains(@class,'errorsList')]//li[contains(.,'__TEXT__')]    # Replace __TEXT__ with specific message"
        self._variables["locTemplate_text_alertMsg_cNewModal"] = self.__locTemplate_text_alertMsg_cNewModal
        self.__loc_text_checkedRecordType_cNewModal = "xpath=//label[@class='slds-radio' and .//input[@checked=\"checked\"]]//span[@class='slds-form-element__label']"
        self._variables["loc_text_checkedRecordType_cNewModal"] = self.__loc_text_checkedRecordType_cNewModal
        self.__locTemplate_checkbox_recordType_cNewModal = "xpath=//label[@class='slds-radio']//span[@class='slds-form-element__label' and text()='__TYPE__']  # replace __TYPE__ with record type"
        self._variables["locTemplate_checkbox_recordType_cNewModal"] = self.__locTemplate_checkbox_recordType_cNewModal
        self.__loc_btn_recordTypeDropdown_cNewModal = "xpath=//div[@class='recordType']//a"
        self._variables["loc_btn_recordTypeDropdown_cNewModal"] = self.__loc_btn_recordTypeDropdown_cNewModal
        self.__locTemplate_text_recordTypeOption_cNewModal = "xpath=//a[@role='option'][@title='__NAME__']    # Replace __NAME__ with option name."
        self._variables["locTemplate_text_recordTypeOption_cNewModal"] = self.__locTemplate_text_recordTypeOption_cNewModal
        self.__locTemplate_input_dateField_cNewModal = "xpath=//div[contains(@data-target-selection-name,'__TEXT__')]//lightning-datepicker//input    # replace __TEXT__ with field name"
        self._variables["locTemplate_input_dateField_cNewModal"] = self.__locTemplate_input_dateField_cNewModal
        self.__loc_btn_uploadFiles_cNewModal = "xpath=//*[self::button or self::a][.//span[normalize-space()='Upload Files']]"
        self._variables["loc_btn_uploadFiles_cNewModal"] = self.__loc_btn_uploadFiles_cNewModal
        self.__loc_block_files_cNewModal = "xpath=//input[@type='file']"
        self._variables["loc_block_files_cNewModal"] = self.__loc_block_files_cNewModal
        self.__locTemplate_block_searchButton_cNewModal = "xpath=//*[.//*[contains(text(),'__NAME__')] and contains(@class,'form-element')]//div[contains(@class,'searchButton') or contains(@class,'slds-dropdown')]//span[contains(@class,'slds-truncate') or contains(@title,'Show more results')]    # Replace __NAME__ with field name."
        self._variables["locTemplate_block_searchButton_cNewModal"] = self.__locTemplate_block_searchButton_cNewModal
        self.__loc_link_singleResult_cNewModal = "xpath=(//div[contains(@class,'forceSearchSearch')]//a[contains(@class,'outputLookupLink')][@href])"
        self._variables["loc_link_singleResult_cNewModal"] = self.__loc_link_singleResult_cNewModal
        self.__loc_btn_singleResult_cNewModal = "xpath=(//tr[@role='row'][@data-row-number='1']//span[contains(@class,'radio')])[1]"
        self._variables["loc_btn_singleResult_cNewModal"] = self.__loc_btn_singleResult_cNewModal
        self.__locTemplate_link_searchItem_cNewModal = "xpath=//div[contains(@class,'full forcePageBlock')]//span[.='__NAME__']    # Replace __NAME__ with option name."
        self._variables["locTemplate_link_searchItem_cNewModal"] = self.__locTemplate_link_searchItem_cNewModal
        self.__locTemplate_block_dropdownTrigger_cNewModal = "xpath=//*[contains(@class,'form-element') or contains(@class,'uiInput')][./label[contains(.,'__NAME__')]]//div[contains(@class,'slds-listbox_vertical')]    # Replace __NAME__ with field name."
        self._variables["locTemplate_block_dropdownTrigger_cNewModal"] = self.__locTemplate_block_dropdownTrigger_cNewModal

    def verify_new_modal_by_name_loaded(self, txt_name= None):
        '''Verify New Modal By Name Loaded - MIGRATED\nVerify whether the new modal by name loaded or not.\n*Argument:*\n- ${txt_name} - Text of modal name.'''
        self._log_keyword_start("Verify New Modal By Name Loaded")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_modal_cNewModal}    Replace String    ${locTemplate_block_modal_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_modal_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("block_modal_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    1s   Wait Until Element Is Visible     ${block_modal_cNewModal}    ${WAIT}    The modal of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Visible", "${block_modal_cNewModal}", "${WAIT}", "The modal of '${txt_name}' is not visible.")
        return None

    def verify_new_modal_by_name_disappeared(self, txt_name= None):
        '''Verify New Modal By Name Disappeared - MIGRATED\nVerify whether the new modal by name disappeared or not.\n*Argument:*\n- ${txt_name} - Text of modal name.'''
        self._log_keyword_start("Verify New Modal By Name Disappeared")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_modal_cNewModal}    Replace String    ${locTemplate_block_modal_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_modal_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("block_modal_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    1s    Wait Until Element Is Not Visible     ${block_modal_cNewModal}    ${WAIT}    The modal of '${txt_name}' is visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Not Visible", "${block_modal_cNewModal}", "${WAIT}", "The modal of '${txt_name}' is visible.")
        return None

    def get_the_checked_record_type_in_new_modal(self):
        '''Get The Checked Record Type In New Modal - MIGRATED\nReturns the text of checked record type in new modal.\n*Returns:*\n- ${txt_recordType} - The text of record type.'''
        self._log_keyword_start("Get The Checked Record Type In New Modal")
        self._log_step("Wait Until Element Is Visible     ${loc_text_checkedRecordType_cNewModal}    ${WAIT}    The checked radio button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_checkedRecordType_cNewModal}", "${WAIT}", "The checked radio button is not visible.")
        self._log_step("${txt_recordType}    Get Text    ${loc_text_checkedRecordType_cNewModal}")
        _result = self.run_step("Get Text", "${loc_text_checkedRecordType_cNewModal}")
        self.set_var("txt_recordType", _result)
        self._log_step("Return From Keyword    ${txt_recordType}")
        self.run_step("Return From Keyword", "${txt_recordType}")
        return None

    def click_record_type_by_name_in_new_modal(self, recordtype= None):
        '''Click Record Type By Name In New Modal - MIGRATED\nClicks on the given record type in new modal.\n*Argument(s):*\n- ${recordType} - The text of record type.'''
        self._log_keyword_start("Click Record Type By Name In New Modal")
        self.set_var("recordtype", recordtype)
        self._log_step("${loc_checkbox_recordType}    Replace String    ${locTemplate_checkbox_recordType_cNewModal}    __TYPE__    ${recordType}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_recordType_cNewModal}", "__TYPE__", "${recordType}")
        self.set_var("loc_checkbox_recordType", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_checkbox_recordType}    ${WAIT}    The '${recordType}' radio button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_checkbox_recordType}", "${WAIT}", "The '${recordType}' radio button is not visible.")
        self._log_step("Click Element    ${loc_checkbox_recordType}")
        self.run_step("Click Element", "${loc_checkbox_recordType}")
        return None

    def confirm_specific_record_type_by_name_in_new_modal(self, recordtype= None):
        '''Confirm Specific Record Type By Name In New Modal - MIGRATED\nVerify the given record type if it is displayed in new modal.\n*Argument(s):*\n- ${recordType} - The text of record type.'''
        self._log_keyword_start("Confirm Specific Record Type By Name In New Modal")
        self.set_var("recordtype", recordtype)
        self._log_step("${loc_checkbox_recordType}    Replace String    ${locTemplate_checkbox_recordType_cNewModal}    __TYPE__    ${recordType}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_recordType_cNewModal}", "__TYPE__", "${recordType}")
        self.set_var("loc_checkbox_recordType", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_checkbox_recordType}    ${WAIT}    The '${recordType}' radio button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_checkbox_recordType}", "${WAIT}", "The '${recordType}' radio button is not visible.")
        return None

    def confirm_specific_input_field_is_displayed_in_new_modal(self, txt_name= None):
        '''Confirm Specific Input Field Is Displayed In New Modal - MIGRATED\nChecks whether the specific field by name is displayed in new modal.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Input Field Is Displayed In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${locator}    Replace String    ${locTemplate_input_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible     ${locator}    ${WAIT}    The input box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The input box of '${txt_name}' is not visible.")
        return None

    def input_value_to_specific_field_by_name_in_new_modal(self, txt_name= None, txt= None):
        '''Input Value To Specific Field By Name In New Modal - MIGRATED\nInput value to specific field by name in new modal.\n*Argument:*\n- ${txt} - Text to be entered.\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Input Value To Specific Field By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self.set_var("txt", txt)
        self._log_step("${locator}    Replace String    ${locTemplate_input_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${locator}    ${WAIT}    The input box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${locator}", "${WAIT}", "The input box of '${txt_name}' is not visible.")
        self._log_step("Input Text    ${locator}    ${txt}")
        self.run_step("Input Text", "${locator}", "${txt}")
        return None

    def input_value_to_phone_field_in_new_contact_modal(self, txt= None):
        '''Input Value To Phone Field In New Contact Modal - MIGRATED\nInput value to the phone field in new modal.\n*Argument:*\n- ${txt} - Text to be entered.'''
        self._log_keyword_start("Input Value To Phone Field In New Contact Modal")
        self.set_var("txt", txt)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${loc_input_phoneField_cNewModal}    ${WAIT}    The input box of 'Phone' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${loc_input_phoneField_cNewModal}", "${WAIT}", "The input box of 'Phone' is not visible.")
        self._log_step("Input Text    ${loc_input_phoneField_cNewModal}    ${txt}")
        self.run_step("Input Text", "${loc_input_phoneField_cNewModal}", "${txt}")
        return None

    def get_value_of_specific_field_by_name_in_new_modal(self, txt_name= None):
        '''Get Value Of Specific Field By Name In New Modal - MIGRATED\nReturns the value of specific field by name in new modal.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt} - The text of field value.'''
        self._log_keyword_start("Get Value Of Specific Field By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${locator}    Replace String    ${locTemplate_input_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("locator", _result)
        self._log_step("${loc}    Set Variable If    '${txt_name}'=='Account'    ${loc_input_accountField_cNewModal}    ${locator}")
        _result = self.run_step("Set Variable If", "'${txt_name}'=='Account'", "${loc_input_accountField_cNewModal}", "${locator}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${loc}    ${WAIT}    The input box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${loc}", "${WAIT}", "The input box of '${txt_name}' is not visible.")
        self._log_step("${txt}    Get Element Attribute    ${loc}    placeholder")
        _result = self.run_step("Get Element Attribute", "${loc}", "placeholder")
        self.set_var("txt", _result)
        self._log_step("Return From Keyword    ${txt}")
        self.run_step("Return From Keyword", "${txt}")
        return None

    def select_option_by_name_from_auto_suggestion_in_new_modal(self, txt_name= None, txt= None):
        '''Select Option By Name From Auto Suggestion In New Modal - MIGRATED\nSelect option from auto suggestion for specific field by name in new modal.\n*Argument(s):*\n- ${txt} - Text to be selected.\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Select Option By Name From Auto Suggestion In New Modal")
        self.set_var("txt_name", txt_name)
        self.set_var("txt", txt)
        self._log_step("${loc_option_specificValueInAutoSuggestion_cNewModal}    Replace String    ${locTemplate_option_specificValueInAutoSuggestion_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_option_specificValueInAutoSuggestion_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("loc_option_specificValueInAutoSuggestion_cNewModal", _result)
        self._log_step("${option_specificValueInAutoSuggestion_cNewModal}    Replace String    ${loc_option_specificValueInAutoSuggestion_cNewModal}    __OPTION__    ${txt}")
        _result = self.run_step("Replace String", "${loc_option_specificValueInAutoSuggestion_cNewModal}", "__OPTION__", "${txt}")
        self.set_var("option_specificValueInAutoSuggestion_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${option_specificValueInAutoSuggestion_cNewModal}    ${WAIT}    The option '${txt}' in auto suggestion of '${txt_name}' field is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${option_specificValueInAutoSuggestion_cNewModal}", "${WAIT}", "The option '${txt}' in auto suggestion of '${txt_name}' field is not visible.")
        self._log_step("Click Element    ${option_specificValueInAutoSuggestion_cNewModal}")
        self.run_step("Click Element", "${option_specificValueInAutoSuggestion_cNewModal}")
        return None

    def input_value_to_email_in_new_modal(self, email= None):
        '''Input Value To Email In New Modal - MIGRATED\nInput the value to email in Contact email modal.\n*Argument(s):*\n- ${email} - Text to be entered.'''
        self._log_keyword_start("Input Value To Email In New Modal")
        self.set_var("email", email)
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${loc_text_email_cNewModal}    ${WAIT}    The input box of email is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${loc_text_email_cNewModal}", "${WAIT}", "The input box of email is not visible.")
        self._log_step("Input Text    ${loc_text_email_cNewModal}    ${email}")
        self.run_step("Input Text", "${loc_text_email_cNewModal}", "${email}")
        return None

    def click_specific_field_close_icon_in_new_modal(self, txt_name= None):
        '''Click Specific Field Close Icon In New Modal - MIGRATED\nClick specific input field close icon by name in new modal.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Specific Field Close Icon In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${icon_specificFieldClose_cNewModal}    Replace String    ${locTemplate_icon_specificFieldClose_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_icon_specificFieldClose_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("icon_specificFieldClose_cNewModal", _result)
        self._log_step("${isVisible}   Run Keyword And Return Status     Wait Until Element Is Visible     ${icon_specificFieldClose_cNewModal}    ${WAIT}    The close icon of '${txt_name}' field is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${icon_specificFieldClose_cNewModal}", "${WAIT}", "The close icon of '${txt_name}' field is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Run Keyword If     ${isVisible}    Click Element Using Javascript    ${icon_specificFieldClose_cNewModal}")
        self.run_step("Run Keyword If", "${isVisible}", "Click Element Using Javascript", "${icon_specificFieldClose_cNewModal}")
        return None

    def click_option_by_name_in_new_modal(self, txt_name= None):
        '''Click Option By Name In New Modal - MIGRATED\nClick specific option by name in new modal.\n*Argument:*\n- ${txt_name} - Text of option name.'''
        self._log_keyword_start("Click Option By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_option_cNewModal}    Replace String    ${locTemplate_link_option_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_option_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("link_option_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    1    Page Should Contain Element     ${link_option_cNewModal}    The '${txt_name}' option is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Page Should Contain Element", "${link_option_cNewModal}", "The '${txt_name}' option is not visible.")
        self._log_step("Click Element Using Javascript    ${link_option_cNewModal}")
        self.run_step("Click Element Using Javascript", "${link_option_cNewModal}")
        self._log_step("Sleep    5s    Wait the option selected.")
        self.run_step("Sleep", "5s", "Wait the option selected.")
        return None

    def select_random_demo_option_by_dropdown_name_in_new_modal(self, txt_dropdownname= None):
        '''Select Random Demo Option By Dropdown Name In New Modal - MIGRATED\nReturns the option list of specific dropdown in new modal.\n*Argument:*\n- ${txt_dropdownName} - Text of dropdown name.'''
        self._log_keyword_start("Select Random Demo Option By Dropdown Name In New Modal")
        self.set_var("txt_dropdownname", txt_dropdownname)
        self._log_step("Click Dropdown By Name In New Modal    ${txt_dropdownName}")
        self.run_step("Click Dropdown By Name In New Modal", "${txt_dropdownName}")
        self._log_step("Wait Until Element Is Visible     ${loc_link_dropdownOption_cNewModal}    ${WAIT}    The option popup of '${txt_dropdownName}' dropdown is not expanded.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_dropdownOption_cNewModal}", "${WAIT}", "The option popup of '${txt_dropdownName}' dropdown is not expanded.")
        self._log_step("${count}    Get Element Count    ${loc_link_dropdownOption_cNewModal}")
        _result = self.run_step("Get Element Count", "${loc_link_dropdownOption_cNewModal}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${index}  Generate Random Number    2    ${count}")
        _result = self.run_step("Generate Random Number", "2", "${count}")
        self.set_var("index", _result)
        self._log_step("${option}    Get Text    ${loc_link_dropdownOption_cNewModal}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_link_dropdownOption_cNewModal}\\[${index}]")
        self.set_var("option", _result)
        self._log_step("${demoOption}    Run Keyword And Return Status    Should Contain    ${option}    Demo")
        _result = self.run_step("Run Keyword And Return Status", "Should Contain", "${option}", "Demo")
        self.set_var("demoOption", _result)
        self._log_step("Exit For Loop If    ${demoOption}")
        self.run_step("Exit For Loop If", "${demoOption}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Scroll To ELement    ${loc_link_dropdownOption_cNewModal}\\[${index}]")
        self.run_step("Scroll To ELement", "${loc_link_dropdownOption_cNewModal}\\[${index}]")
        self._log_step("Click Element Using Javascript   ${loc_link_dropdownOption_cNewModal}\\[${index}]")
        self.run_step("Click Element Using Javascript", "${loc_link_dropdownOption_cNewModal}\\[${index}]")
        return None

    def click_dropdown_by_name_in_new_modal(self, txt_name= None):
        '''Click Dropdown By Name In New Modal - MIGRATED\nClick specific dropdown by name in new modal.\n*Argument:*\n- ${txt_name} - Text of dropdown name.'''
        self._log_keyword_start("Click Dropdown By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${dropdown_specifcField_cNewModal}    Replace String    ${locTemplate_dropdown_specifcField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("dropdown_specifcField_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible     ${dropdown_specifcField_cNewModal}    ${WAIT}    The '${txt_name}' dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_specifcField_cNewModal}", "${WAIT}", "The '${txt_name}' dropdown is not visible.")
        self._log_step("Run Keyword And Ignore Error   Set Focus To Element    ${dropdown_specifcField_cNewModal}")
        self.run_step("Run Keyword And Ignore Error", "Set Focus To Element", "${dropdown_specifcField_cNewModal}")
        self._log_step("Click Element Using Javascript    ${dropdown_specifcField_cNewModal}")
        self.run_step("Click Element Using Javascript", "${dropdown_specifcField_cNewModal}")
        self._log_step("Sleep    8s  # Wait for dropdown loaded")
        self.run_step("Sleep", "8s", "# Wait for dropdown loaded")
        return None

    def get_dropdown_value_by_name_in_new_modal(self, txt_name= None):
        '''Get Dropdown Value By Name In New Modal - MIGRATED\nReturns the value of specific dropdown by name in new modal.\n*Argument:*\n- ${txt_name} - Text of dropdown name.\n*Returns:*\n- ${txt_dropdown} - The value of dropdown.'''
        self._log_keyword_start("Get Dropdown Value By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${dropdown_specifcField_cNewModal}    Replace String    ${locTemplate_dropdown_specifcField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("dropdown_specifcField_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible     ${dropdown_specifcField_cNewModal}    ${WAIT}    The '${txt_name}' dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_specifcField_cNewModal}", "${WAIT}", "The '${txt_name}' dropdown is not visible.")
        self._log_step("${txt_dropdown}    Get Text    ${dropdown_specifcField_cNewModal}")
        _result = self.run_step("Get Text", "${dropdown_specifcField_cNewModal}")
        self.set_var("txt_dropdown", _result)
        self._log_step("Return From Keyword    ${txt_dropdown}")
        self.run_step("Return From Keyword", "${txt_dropdown}")
        return None

    def click_specific_dropdown_trigger_by_name_in_new_modal(self, field_name= None):
        '''Click Specific Dropdown Trigger By Name In New Modal - MIGRATED\nClick specific dropdown by name in new modal.\n*Argument:*\n- ${field_name} - Text of specific dropdown name.'''
        self._log_keyword_start("Click Specific Dropdown Trigger By Name In New Modal")
        self.set_var("field_name", field_name)
        self._log_step("${loc_dropdownTrigger}  Replace String    ${locTemplate_block_dropdownTrigger_cNewModal}    __NAME__    ${field_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_dropdownTrigger_cNewModal}", "__NAME__", "${field_name}")
        self.set_var("loc_dropdownTrigger", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_dropdownTrigger}    ${WAIT}    The '${field_name}' dropdown trigger is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdownTrigger}", "${WAIT}", "The '${field_name}' dropdown trigger is not visible.")
        self._log_step("Click Element    ${loc_dropdownTrigger}")
        self.run_step("Click Element", "${loc_dropdownTrigger}")
        return None

    def select_option_under_dropdown_in_new_modal(self, txt_dropdown= None, txt_option= None):
        '''Select Option Under Dropdown In New Modal - MIGRATED\nSelect specific option under the dropdown in new modal.\n*Argument:*\n- ${txt_dropdown} - Text of dropdown name.\n- ${txt_option} - Text of option name.'''
        self._log_keyword_start("Select Option Under Dropdown In New Modal")
        self.set_var("txt_dropdown", txt_dropdown)
        self.set_var("txt_option", txt_option)
        self._log_step("Sleep    6s    # Wait browser's notification show.")
        self.run_step("Sleep", "6s", "# Wait browser's notification show.")
        self._log_step("Click Dropdown By Name In New Modal    ${txt_dropdown}")
        self.run_step("Click Dropdown By Name In New Modal", "${txt_dropdown}")
        self._log_step("Click Option By Name In New Modal    ${txt_option}")
        self.run_step("Click Option By Name In New Modal", "${txt_option}")
        return None

    def is_specific_button_displayed_in_new_modal(self, txt_name= None):
        '''Is Specific Button Displayed In New Modal - MIGRATED\nReturns a boolean indicating whether the given button is displayed or not.\n*Argument:*\n- ${txt_name} - Text of button name.\n*Returns:*\n- ${isDisplayed} - (Boolean) True if the given button displayed. False otherwise.'''
        self._log_keyword_start("Is Specific Button Displayed In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_specifcBtn_cNewModal}    Replace String    ${locTemplate_btn_specifcBtn_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("btn_specifcBtn_cNewModal", _result)
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Element Is Visible     ${btn_specifcBtn_cNewModal}    ${WAIT}    The '${txt_name}' button is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${btn_specifcBtn_cNewModal}", "${WAIT}", "The '${txt_name}' button is not visible.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        return None

    def click_button_by_name_in_new_modal(self, txt_name= None):
        '''Click Button By Name In New Modal - MIGRATED\nClick button by name in new modal.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_specifcBtn_cNewModal}    Replace String    ${locTemplate_btn_specifcBtn_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("btn_specifcBtn_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_specifcBtn_cNewModal}    ${WAIT}    The '${txt_name}' button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_specifcBtn_cNewModal}", "${WAIT}", "The '${txt_name}' button is not visible.")
        self._log_step("Run Keyword And Ignore Error   Set Focus To Element    ${btn_specifcBtn_cNewModal}")
        self.run_step("Run Keyword And Ignore Error", "Set Focus To Element", "${btn_specifcBtn_cNewModal}")
        self._log_step("Click Element Using Javascript    ${btn_specifcBtn_cNewModal}")
        self.run_step("Click Element Using Javascript", "${btn_specifcBtn_cNewModal}")
        return None

    def select_any_option_from_specific_lookup_dropdown_in_new_modal(self, txt_lookupdropdown= None):
        '''Select Any Option From Specific Lookup Dropdown In New Modal - MIGRATED\nSelect option display in specific lookup dropdown randomly in new modal.\n*Argument:*\n- ${txt_lookupDropdown} - Text of lookup dropdown on the popup, eg. Partner, Primary Campaign Source and so on.'''
        self._log_keyword_start("Select Any Option From Specific Lookup Dropdown In New Modal")
        self.set_var("txt_lookupdropdown", txt_lookupdropdown)
        self._log_step("${link_lookupOption_cNewModal}    Replace String    ${locTemplate_link_lookupOption_cNewModal}    __NAME__    ${txt_lookupDropdown}")
        _result = self.run_step("Replace String", "${locTemplate_link_lookupOption_cNewModal}", "__NAME__", "${txt_lookupDropdown}")
        self.set_var("link_lookupOption_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2min    2s    Wait Until Element Is Visible    ${link_lookupOption_cNewModal}   ${WAIT}  There is no option displayed in the '${txt_lookupDropdown}' lookup dropdown.")
        self.run_step("Wait Until Keyword Succeeds", "2min", "2s", "Wait Until Element Is Visible", "${link_lookupOption_cNewModal}", "${WAIT}", "There is no option displayed in the '${txt_lookupDropdown}' lookup dropdown.")
        self._log_step("${count}=    Get Element Count    ${link_lookupOption_cNewModal}")
        _result = self.run_step("Get Element Count", "${link_lookupOption_cNewModal}")
        self.set_var("count", _result)
        self._log_step("${index}  Generate Random Number    1    ${count}")
        _result = self.run_step("Generate Random Number", "1", "${count}")
        self.set_var("index", _result)
        self._log_step("Scroll To ELement    ${link_lookupOption_cNewModal}\\[${index}]")
        self.run_step("Scroll To ELement", "${link_lookupOption_cNewModal}\\[${index}]")
        self._log_step("Click Element Using Javascript   ${link_lookupOption_cNewModal}\\[${index}]")
        self.run_step("Click Element Using Javascript", "${link_lookupOption_cNewModal}\\[${index}]")
        return None

    def select_today_in_close_date_overlay_in_new_modal(self):
        '''Select Today In Close Date Overlay In New Modal - MIGRATED\nSelect today from close date overlay in the modal.'''
        self._log_keyword_start("Select Today In Close Date Overlay In New Modal")
        self._log_step("Wait Until Element Is Visible    ${loc_block_today_cNewModal}    ${WAIT}    Today option is not visible as today is not setup to default.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_today_cNewModal}", "${WAIT}", "Today option is not visible as today is not setup to default.")
        self._log_step("Click Element Using Javascript    ${loc_block_today_cNewModal}")
        self.run_step("Click Element Using Javascript", "${loc_block_today_cNewModal}")
        return None

    def select_specific_date_in_calendar_overlay_in_new_modal(self, date= None):
        '''Select Specific Date In Calendar Overlay In New Modal - MIGRATED\nSelect specific date from calendar overlay in the new modal.\n*Arguments:*\n- ${date} - The specific date to be selected.'''
        self._log_keyword_start("Select Specific Date In Calendar Overlay In New Modal")
        self.set_var("date", date)
        self._log_step("${block_date_cNewModal}    Replace String    ${locTemplate_block_date_cNewModal}    __DATE__    ${date}")
        _result = self.run_step("Replace String", "${locTemplate_block_date_cNewModal}", "__DATE__", "${date}")
        self.set_var("block_date_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible    ${block_date_cNewModal}    ${WAIT}    The specific date is not visible in the calendar modal.")
        self.run_step("Wait Until Element Is Visible", "${block_date_cNewModal}", "${WAIT}", "The specific date is not visible in the calendar modal.")
        self._log_step("Click Element    ${block_date_cNewModal}")
        self.run_step("Click Element", "${block_date_cNewModal}")
        return None

    def get_field_value_by_name_in_new_modal(self, txt_name= None):
        '''Get Field Value By Name In New Modal - MIGRATED\nGet the field value with given name in the modal.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt_value} - Text of field value.'''
        self._log_keyword_start("Get Field Value By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_fieldValue_cNewModal}    Replace String    ${locTemplate_block_fieldValue_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_fieldValue_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("block_fieldValue_cNewModal", _result)
        self._log_step("${input_fieldValue_cNewModal}    Replace String    ${locTemplate_input_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("input_fieldValue_cNewModal", _result)
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${block_fieldValue_cNewModal}    ${WAIT}    The '${txt_name}' field is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${block_fieldValue_cNewModal}", "${WAIT}", "The '${txt_name}' field is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("${isInputVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${input_fieldValue_cNewModal}    ${WAIT}    The '${txt_name}' field is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${input_fieldValue_cNewModal}", "${WAIT}", "The '${txt_name}' field is not visible.")
        self.set_var("isInputVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible} and not ${isInputVisible}      ${EMPTY}")
        self.run_step("Return From Keyword If", "not ${isVisible} and not ${isInputVisible}", "${EMPTY}")
        self._log_step("${txt_value}    Run Keyword If    ${isVisible}    Get Text    ${block_fieldValue_cNewModal}    ELSE Get Element Attribute ${input_fieldValue_cNewModal} data-value")
        _result = self.run_step("Run Keyword If", "${isVisible}", "Get Text", "${block_fieldValue_cNewModal}", "ELSE Get Element Attribute ${input_fieldValue_cNewModal} data-value")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def fill_out_specific_fields_in_new_modal(self, fields= None, values= None):
        '''Fill Out Specific Fields In New Modal - MIGRATED\nInput value to specific field with given on new modal.\n*Argument(s):*\n- ${fields} - The fields to be inputed.\n- ${values} - The text to be entered.'''
        self._log_keyword_start("Fill Out Specific Fields In New Modal")
        self.set_var("fields", fields)
        self.set_var("values", values)
        self._log_step("${dropdownFields}    Create List    Payment Type    Bank Account Type    Country    Lead Source    Brand    Market    Expertise    Card Type    Card Expiration Month    Card Expiration Year    Stage Modification Type Bill By Sold By Account Source Account Hierarchy Type Business Unit")
        _result = self.run_step("Create List", "Payment Type", "Bank Account Type", "Country", "Lead Source", "Brand", "Market", "Expertise", "Card Type", "Card Expiration Month", "Card Expiration Year", "Stage Modification Type Bill By Sold By Account Source Account Hierarchy Type Business Unit")
        self.set_var("dropdownFields", _result)
        self._log_step("${textareaFields}    Create List    Street    Street Address 1    Shipping Street    Billing Street")
        _result = self.run_step("Create List", "Street", "Street Address 1", "Shipping Street", "Billing Street")
        self.set_var("textareaFields", _result)
        self._log_step("FOR    ${index}    IN RANGE    len(@{fields})")
        self.run_step("FOR", "${index}", "IN RANGE", "len(@{fields})")
        self._log_step("${index}    Convert To Integer    ${index}")
        _result = self.run_step("Convert To Integer", "${index}")
        self.set_var("index", _result)
        self._log_step("${value}    Get From Dictionary    ${values}    ${fields[${index}]}")
        _result = self.run_step("Get From Dictionary", "${values}", "${fields[${index}]}")
        self.set_var("value", _result)
        self._log_step("Run Keyword If    '${fields[${index}]}' in ${dropdownFields}    Select Option Under Dropdown In New Modal    ${fields[${index}]}    ${value}    ELSE IF '${fields[${index}]}' in ${textareaFields} Input Value To Textarea Field By Name In New Modal ${fields[${index}]} ${value}    ELSE IF '${fields[${index}]}' == 'Expertise(WebMD)' Move Selection To Specific Box On Edit Quote Page Expertise(WebMD) ${expertise}    ELSE IF '${fields[${index}]}' == 'Email' Input Value To Email In New Modal ${value}    ELSE Input Value To Specific Field By Name In New Modal ${fields[${index}]} ${value}")
        self.run_step("Run Keyword If", "'${fields[${index}]}' in ${dropdownFields}", "Select Option Under Dropdown In New Modal", "${fields[${index}]}", "${value}", "ELSE IF '${fields[${index}]}' in ${textareaFields} Input Value To Textarea Field By Name In New Modal ${fields[${index}]} ${value}", "ELSE IF '${fields[${index}]}' == 'Expertise(WebMD)' Move Selection To Specific Box On Edit Quote Page Expertise(WebMD) ${expertise}", "ELSE IF '${fields[${index}]}' == 'Email' Input Value To Email In New Modal ${value}", "ELSE Input Value To Specific Field By Name In New Modal ${fields[${index}]} ${value}")
        self._log_step("END")
        self.run_step("END")
        return None

    def click_checkbox_by_name_in_new_modal(self, txt_name= None):
        '''Click Checkbox By Name In New Modal - MIGRATED\nClick the checkbox by name with given on new modal.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Checkbox By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${input_checkBox_cNewModal}    Replace String    ${locTemplate_input_checkBox_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_checkBox_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("input_checkBox_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s     Wait Until Element Is Visible    ${input_checkBox_cNewModal}    ${WAIT}    The checkbox of '${txt_name}' is not visible in the modal.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${input_checkBox_cNewModal}", "${WAIT}", "The checkbox of '${txt_name}' is not visible in the modal.")
        self._log_step("Click Element Using Javascript    ${input_checkBox_cNewModal}")
        self.run_step("Click Element Using Javascript", "${input_checkBox_cNewModal}")
        return None

    def select_specific_checkbox_in_new_modal(self, txt_checkbox= None):
        '''Select Specific Checkbox In New Modal - MIGRATED\nClicks and selects the Paper Contract checbox.\n*Argument:*\n- ${txt_checkbox} - The text of checkbox that you want to check.'''
        self._log_keyword_start("Select Specific Checkbox In New Modal")
        self.set_var("txt_checkbox", txt_checkbox)
        self._log_step("${loc_checkbox}    Set Variable    ${locTemplate_checkbox_fieldName_cNewModal.replace('__NAME__','${txt_checkbox}')}")
        _result = self.run_step("Set Variable", "${locTemplate_checkbox_fieldName_cNewModal.replace('__NAME__','${txt_checkbox}')}")
        self.set_var("loc_checkbox", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s     Wait Until Page Contains Element    ${loc_checkbox}    ${WAIT}   The specific checkbox is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Page Contains Element", "${loc_checkbox}", "${WAIT}", "The specific checkbox is not visible.")
        self._log_step("Scroll To Element    ${loc_checkbox}")
        self.run_step("Scroll To Element", "${loc_checkbox}")
        self._log_step("Click Element Using Javascript    ${loc_checkbox}")
        self.run_step("Click Element Using Javascript", "${loc_checkbox}")
        return None

    def is_specific_checkbox_checked_in_new_modal(self, txt_checkbox= None):
        '''Is Specific Checkbox Checked In New Modal - MIGRATED\nReturns a boolean indicating whether the checkbox by name is checked in new modal.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${isEnabled} - (Boolean) True if the specific checkbox is checked. False otherwise.'''
        self._log_keyword_start("Is Specific Checkbox Checked In New Modal")
        self.set_var("txt_checkbox", txt_checkbox)
        self._log_step("${loc_checkbox}    Set Variable    ${locTemplate_checkbox_fieldName_cNewModal.replace('__NAME__','${txt_checkbox}')}")
        _result = self.run_step("Set Variable", "${locTemplate_checkbox_fieldName_cNewModal.replace('__NAME__','${txt_checkbox}')}")
        self.set_var("loc_checkbox", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Page Should Contain Element    ${loc_checkbox}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Page Should Contain Element", "${loc_checkbox}")
        self._log_step("${isChecked}    Run Keyword and Return Status    Checkbox Should Be Selected     ${loc_checkbox}")
        _result = self.run_step("Run Keyword and Return Status", "Checkbox Should Be Selected", "${loc_checkbox}")
        self.set_var("isChecked", _result)
        self._log_step("Return From Keyword    ${isChecked}")
        self.run_step("Return From Keyword", "${isChecked}")
        return None

    def is_specific_checkbox_enabled_in_new_modal(self, txt_name= None):
        '''Is Specific Checkbox Enabled In New Modal - MIGRATED\nReturns a boolean indicating whether the checkbox by name is enbaled in new modal.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${isEnabled} - (Boolean) True if the specific checkbox is enable. False otherwise.'''
        self._log_keyword_start("Is Specific Checkbox Enabled In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${input_checkBox_cNewModal}    Replace String    ${locTemplate_input_checkBox_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_checkBox_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("input_checkBox_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Page Should Contain Element    ${input_checkBox_cNewModal}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Page Should Contain Element", "${input_checkBox_cNewModal}")
        self._log_step("${isEnabled}    Run Keyword and Return Status    Checkbox Should Be Selected     ${input_checkBox_cNewModal}")
        _result = self.run_step("Run Keyword and Return Status", "Checkbox Should Be Selected", "${input_checkBox_cNewModal}")
        self.set_var("isEnabled", _result)
        self._log_step("Return From Keyword    ${isEnabled}")
        self.run_step("Return From Keyword", "${isEnabled}")
        return None

    def input_value_to_textarea_field_by_name_in_new_modal(self, txt_name= None, txt= None):
        '''Input Value To Textarea Field By Name In New Modal - MIGRATED\nInput value to textarea field by name with given in new modal.\n*Argument:*\n- ${txt} - Text to be entered.\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Input Value To Textarea Field By Name In New Modal")
        self.set_var("txt_name", txt_name)
        self.set_var("txt", txt)
        self._log_step("${textarea_specifcField_cNewModal}    Replace String    ${locTemplate_textarea_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_textarea_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("textarea_specifcField_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible     ${textarea_specifcField_cNewModal}    ${WAIT}    The textarea box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${textarea_specifcField_cNewModal}", "${WAIT}", "The textarea box of '${txt_name}' is not visible.")
        self._log_step("Input Text    ${textarea_specifcField_cNewModal}    ${txt}")
        self.run_step("Input Text", "${textarea_specifcField_cNewModal}", "${txt}")
        self._log_step("Press Keys    ${textarea_specifcField_cNewModal}    RETURN")
        self.run_step("Press Keys", "${textarea_specifcField_cNewModal}", "RETURN")
        self._log_step("Sleep   2s  # Wait for input done")
        self.run_step("Sleep", "2s", "# Wait for input done")
        return None

    def confirm_specific_textarea_field_is_displayed_in_new_modal(self, txt_name= None):
        '''Confirm Specific Textarea Field Is Displayed In New Modal - MIGRATED\nChecks whether the specific field by name is displayed in new modal.\n*Argument:*\n- ${txt_name} - Text of Textarea name.'''
        self._log_keyword_start("Confirm Specific Textarea Field Is Displayed In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${textarea_specifcField_cNewModal}    Replace String    ${locTemplate_textarea_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_textarea_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("textarea_specifcField_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible     ${textarea_specifcField_cNewModal}    ${WAIT}    The textarea box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${textarea_specifcField_cNewModal}", "${WAIT}", "The textarea box of '${txt_name}' is not visible.")
        return None

    def click_input_box_of_date_by_field_name_in_new_modal(self, txt_name= None):
        '''Click Input Box Of Date By Field Name In New Modal - MIGRATED\nClick the input box of date by field name with given.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Input Box Of Date By Field Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${input_date_cNewModal}    Replace String    ${locTemplate_input_date_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_date_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("input_date_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible    ${input_date_cNewModal}    ${WAIT}    The input box of '${txt_name}' is not visible in the modal.")
        self.run_step("Wait Until Element Is Visible", "${input_date_cNewModal}", "${WAIT}", "The input box of '${txt_name}' is not visible in the modal.")
        self._log_step("Scroll To Element    ${input_date_cNewModal}")
        self.run_step("Scroll To Element", "${input_date_cNewModal}")
        self._log_step("Click Element    ${input_date_cNewModal}")
        self.run_step("Click Element", "${input_date_cNewModal}")
        return None

    def click_date_by_field_name_in_new_modal(self, txt_name= None):
        '''Click Date By Field Name In New Modal - MIGRATED\nClick the date by field name with given.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Date By Field Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${txt_name}    Convert To String    ${txt_name}")
        _result = self.run_step("Convert To String", "${txt_name}")
        self.set_var("txt_name", _result)
        self._log_step("${txt_date_cNewModal}    Replace String    ${locTemplate_txt_date_cNewModal}    __DATE__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_txt_date_cNewModal}", "__DATE__", "${txt_name}")
        self.set_var("txt_date_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible    ${txt_date_cNewModal}    ${WAIT}    The date of '${txt_name}' is not visible in the modal.")
        self.run_step("Wait Until Element Is Visible", "${txt_date_cNewModal}", "${WAIT}", "The date of '${txt_name}' is not visible in the modal.")
        self._log_step("Click Element    ${txt_date_cNewModal}")
        self.run_step("Click Element", "${txt_date_cNewModal}")
        return None

    def select_date_by_field_name_in_new_modal(self, txt_name= None, date= None):
        '''Select Date By Field Name In New Modal - MIGRATED\nClick the input box of date, then select specific date.\n*Argument:*\n- ${txt_name} - Text of field name like 'Start'/'End'/'Closed Date/Time'/'Created Date'/'Task Completed Date'/'Task Start Date'.'''
        self._log_keyword_start("Select Date By Field Name In New Modal")
        self.set_var("txt_name", txt_name)
        self.set_var("date", date)
        self._log_step("Click Input Box Of Date By Field Name In New Modal    ${txt_name}")
        self.run_step("Click Input Box Of Date By Field Name In New Modal", "${txt_name}")
        self._log_step("Click Date By Field Name In New Modal    ${date}")
        self.run_step("Click Date By Field Name In New Modal", "${date}")
        return None

    def input_date_by_field_name_in_new_modal(self, field= None, date= None):
        '''Input Date By Field Name In New Modal - MIGRATED\nInput date into Date section in new modal.\n*Argument:*\n- ${field} - Field to input.\n- ${date} - Text of date to input.'''
        self._log_keyword_start("Input Date By Field Name In New Modal")
        self.set_var("field", field)
        self.set_var("date", date)
        self._log_step("${date_cNewModal}    Replace String    ${locTemplate_input_dateField_cNewModal}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_input_dateField_cNewModal}", "__TEXT__", "${field}")
        self.set_var("date_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible    ${date_cNewModal}    ${WAIT}   The Date input section is not displayed in new modal.")
        self.run_step("Wait Until Element Is Visible", "${date_cNewModal}", "${WAIT}", "The Date input section is not displayed in new modal.")
        self._log_step("Click Element Using Javascript    ${date_cNewModal}")
        self.run_step("Click Element Using Javascript", "${date_cNewModal}")
        self._log_step("Clear Element Text    ${date_cNewModal}")
        self.run_step("Clear Element Text", "${date_cNewModal}")
        self._log_step("Input Text    ${date_cNewModal}    ${date}")
        self.run_step("Input Text", "${date_cNewModal}", "${date}")
        self._log_step("Press Keys    ${date_cNewModal}   RETURN")
        self.run_step("Press Keys", "${date_cNewModal}", "RETURN")
        return None

    def click_search_button_in_new_modal(self, txt_name= None):
        '''Click Search Button In New Modal - MIGRATED\nClick the search button in new modal.\n*Argument:*\n- ${txt_name} - Text of field name like 'Campaign/Partner'.'''
        self._log_keyword_start("Click Search Button In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_searchButton_cNewModal}    Replace String    ${locTemplate_block_searchButton_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_searchButton_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("block_searchButton_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible    ${block_searchButton_cNewModal}    30s    The search button for '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_searchButton_cNewModal}", "30s", "The search button for '${txt_name}' is not visible.")
        self._log_step("Click Element   ${block_searchButton_cNewModal}")
        self.run_step("Click Element", "${block_searchButton_cNewModal}")
        return None

    def click_result_link_by_index_in_new_modal(self, index= 1):
        '''Click Result Link By Index In New Modal - MIGRATED\nClick the result link by index in search result section.\n*Argument:*\n- ${index} - Num of result link.'''
        self._log_keyword_start("Click Result Link By Index In New Modal")
        self.set_var("index", index)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_link_singleResult_cNewModal}    ${WAIT}    The result is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_link_singleResult_cNewModal}", "${WAIT}", "The result is not visible.")
        self._log_step("Click Element    ${loc_link_singleResult_cNewModal}")
        self.run_step("Click Element", "${loc_link_singleResult_cNewModal}")
        return None

    def click_result_option_by_index_and_select_in_new_modal(self, index= 1):
        '''Click Result Option By Index And Select In New Modal - MIGRATED\nClick the result link by index in search result section.\n*Argument:*\n- ${index} - Num of result link.'''
        self._log_keyword_start("Click Result Option By Index And Select In New Modal")
        self.set_var("index", index)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_btn_singleResult_cNewModal}    ${WAIT}    The result is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_btn_singleResult_cNewModal}", "${WAIT}", "The result is not visible.")
        self._log_step("Click Element    ${loc_btn_singleResult_cNewModal}")
        self.run_step("Click Element", "${loc_btn_singleResult_cNewModal}")
        self._log_step("Click Button By Name In New Modal    Select")
        self.run_step("Click Button By Name In New Modal", "Select")
        return None

    def click_result_by_index_in_new_modal_and_handle_select_if_needed(self, index= 1):
        '''Click Result By Index In New Modal And Handle Select If Needed - MIGRATED\nClick the result link or button by index in search result section and handle select if needed.\n*Argument:*\n- ${index} - Num of result link/button.'''
        self._log_keyword_start("Click Result By Index In New Modal And Handle Select If Needed")
        self.set_var("index", index)
        self._log_step("${is_link_visible}=    Run Keyword And Return Status    Wait Until Keyword Succeeds    15s    2s    Wait Until Element Is Visible    ${loc_link_singleResult_cNewModal}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "15s", "2s", "Wait Until Element Is Visible", "${loc_link_singleResult_cNewModal}")
        self.set_var("is_link_visible", _result)
        self._log_step("${is_button_visible}=    Run Keyword And Return Status    Element Should Be Visible    ${loc_btn_singleResult_cNewModal}")
        _result = self.run_step("Run Keyword And Return Status", "Element Should Be Visible", "${loc_btn_singleResult_cNewModal}")
        self.set_var("is_button_visible", _result)
        self._log_step("Run Keyword If    ${is_link_visible}    Click Element    ${loc_link_singleResult_cNewModal}    ELSE IF ${is_button_visible} Run Keywords Click Element ${loc_btn_singleResult_cNewModal} AND Click Button By Name In New Modal Select")
        self.run_step("Run Keyword If", "${is_link_visible}", "Click Element", "${loc_link_singleResult_cNewModal}", "ELSE IF ${is_button_visible} Run Keywords Click Element ${loc_btn_singleResult_cNewModal} AND Click Button By Name In New Modal Select")
        return None

    def confirm_search_button_is_visible_in_new_modal(self):
        '''Confirm Search Button Is Visible In New Modal - MIGRATED\nVerify whether search result button is visible or not.'''
        self._log_keyword_start("Confirm Search Button Is Visible In New Modal")
        self._log_step("Wait Until Element Is Visible    ${loc_block_searchButton_cNewModal}    ${WAIT}    The search button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_searchButton_cNewModal}", "${WAIT}", "The search button is not visible.")
        return None

    def search_result_in_new_modal(self, fieldname= "Partner", searchtxt= "test"):
        '''Search Result In New Modal - MIGRATED\nSearch and select result in new modal.\n*Argument:*\n- ${fieldName} - Text of field name.\n- ${searchTxt} - Text to be searched.'''
        self._log_keyword_start("Search Result In New Modal")
        self.set_var("fieldname", fieldname)
        self.set_var("searchtxt", searchtxt)
        self._log_step("${status}    Run Keyword And Return Status    Should Contain    ${fieldName}    Primary Campaign Source")
        _result = self.run_step("Run Keyword And Return Status", "Should Contain", "${fieldName}", "Primary Campaign Source")
        self.set_var("status", _result)
        self._log_step("${field}    Set Variable If    ${status}    Campaign    ${fieldName}")
        _result = self.run_step("Set Variable If", "${status}", "Campaign", "${fieldName}")
        self.set_var("field", _result)
        self._log_step("Sleep   3s  # Wait until modal loaded")
        self.run_step("Sleep", "3s", "# Wait until modal loaded")
        self._log_step("Input Value To Specific Field By Name In New Modal    ${fieldName}   ${searchTxt}")
        self.run_step("Input Value To Specific Field By Name In New Modal", "${fieldName}", "${searchTxt}")
        self._log_step("Sleep    2s    Wait text inputted.")
        self.run_step("Sleep", "2s", "Wait text inputted.")
        self._log_step("Click Input Box By Field Name In New Modal    ${fieldName}")
        self.run_step("Click Input Box By Field Name In New Modal", "${fieldName}")
        self._log_step("Sleep    3s    Wait to load the list.")
        self.run_step("Sleep", "3s", "Wait to load the list.")
        self._log_step("Click Search Button In New Modal    ${field}")
        self.run_step("Click Search Button In New Modal", "${field}")
        self._log_step("Sleep    2s    Wait popup loaded.")
        self.run_step("Sleep", "2s", "Wait popup loaded.")
        self._log_step("#Click Result Link Or Select Option By Index In New Modal")
        self._log_step("Click Result By Index In New Modal And Handle Select If Needed")
        self.run_step("Click Result By Index In New Modal And Handle Select If Needed")
        return None

    def search_result_and_select_option_in_new_modal(self, fieldname= "Partner", searchtxt= "test"):
        '''Search Result And Select Option In New Modal - MIGRATED\nSearch and select result in new modal.\n*Argument:*\n- ${fieldName} - Text of field name.\n- ${searchTxt} - Text to be searched.'''
        self._log_keyword_start("Search Result And Select Option In New Modal")
        self.set_var("fieldname", fieldname)
        self.set_var("searchtxt", searchtxt)
        self._log_step("${status}    Run Keyword And Return Status    Should Contain    ${fieldName}    Primary Campaign Source")
        _result = self.run_step("Run Keyword And Return Status", "Should Contain", "${fieldName}", "Primary Campaign Source")
        self.set_var("status", _result)
        self._log_step("${field}    Set Variable If    ${status}    Campaign    ${fieldName}")
        _result = self.run_step("Set Variable If", "${status}", "Campaign", "${fieldName}")
        self.set_var("field", _result)
        self._log_step("Sleep   3s  # Wait until modal loaded")
        self.run_step("Sleep", "3s", "# Wait until modal loaded")
        self._log_step("Input Value To Specific Field By Name In New Modal    ${fieldName}   ${searchTxt}")
        self.run_step("Input Value To Specific Field By Name In New Modal", "${fieldName}", "${searchTxt}")
        self._log_step("Sleep    2s    Wait text inputted.")
        self.run_step("Sleep", "2s", "Wait text inputted.")
        self._log_step("Click Input Box By Field Name In New Modal    ${fieldName}")
        self.run_step("Click Input Box By Field Name In New Modal", "${fieldName}")
        self._log_step("Click Search Button In New Modal    ${field}")
        self.run_step("Click Search Button In New Modal", "${field}")
        self._log_step("Sleep    2s    Wait popup loaded.")
        self.run_step("Sleep", "2s", "Wait popup loaded.")
        self._log_step("Click Result Option By Index And Select In New Modal")
        self.run_step("Click Result Option By Index And Select In New Modal")
        return None

    def click_input_box_by_field_name_in_new_modal(self, txt_name= None):
        '''Click Input Box By Field Name In New Modal - MIGRATED\nClick input box by name in new modal.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Input Box By Field Name In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${locator}    Replace String    ${locTemplate_input_specificField_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_specificField_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Keyword Succeeds    40s    2s    Wait Until Element Is Visible     ${locator}    ${WAIT}    The input box of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "40s", "2s", "Wait Until Element Is Visible", "${locator}", "${WAIT}", "The input box of '${txt_name}' is not visible.")
        self._log_step("Click Element   ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def confirm_search_item_by_name_is_displayed_in_new_modal(self, txt_name= None):
        '''Confirm Search Item By Name Is Displayed In New Modal - MIGRATED\nVerify whether the search item is displayed in new modal or not.\n*Argument:*\n- ${txt_name} - Text of option name.'''
        self._log_keyword_start("Confirm Search Item By Name Is Displayed In New Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_searchItem_cNewModal}    Replace String    ${locTemplate_link_searchItem_cNewModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_searchItem_cNewModal}", "__NAME__", "${txt_name}")
        self.set_var("link_searchItem_cNewModal", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${link_searchItem_cNewModal}    ${WAIT}    The result of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${link_searchItem_cNewModal}", "${WAIT}", "The result of '${txt_name}' is not visible.")
        return None

    def get_read_only_field_value_by_label_in_new_modal(self, txt_label= None):
        '''Get Read Only Field Value By Label In New Modal - MIGRATED\nReturns the field value with given read only field label in the modal.\n*Argument:*\n- ${txt_label} - Text of read only field label.\n*Returns:*\n- ${txt_value} - Text of read only field value.'''
        self._log_keyword_start("Get Read Only Field Value By Label In New Modal")
        self.set_var("txt_label", txt_label)
        self._log_step("${block_readOnlyFieldValue_cNewModal}    Replace String    ${locTemplate_block_readOnlyFieldValue_cNewModal}    __TEXT__   ${txt_label}")
        _result = self.run_step("Replace String", "${locTemplate_block_readOnlyFieldValue_cNewModal}", "__TEXT__", "${txt_label}")
        self.set_var("block_readOnlyFieldValue_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible     ${block_readOnlyFieldValue_cNewModal}    ${WAIT}    The '${txt_label}' field is not visible in new modal.")
        self.run_step("Wait Until Element Is Visible", "${block_readOnlyFieldValue_cNewModal}", "${WAIT}", "The '${txt_label}' field is not visible in new modal.")
        self._log_step("${txt_value}    Get Text    ${block_readOnlyFieldValue_cNewModal}")
        _result = self.run_step("Get Text", "${block_readOnlyFieldValue_cNewModal}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def click_x_icon_for_pop_up_in_new_modal(self):
        '''Click X Icon For Pop Up In New Modal - MIGRATED\nClick X Icon from pop up in new modal page.'''
        self._log_keyword_start("Click X Icon For Pop Up In New Modal")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_closeIcon_cNewModal}    ${WAIT}    The close icon is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_closeIcon_cNewModal}", "${WAIT}", "The close icon is not visible.")
        self._log_step("Click Element    ${loc_btn_closeIcon_cNewModal}")
        self.run_step("Click Element", "${loc_btn_closeIcon_cNewModal}")
        return None

    def confirm_duplicate_message_is_displayed_in_new_modal(self):
        '''Confirm Duplicate Message Is Displayed In New Modal - MIGRATED\nVerify whether the duplicate message is displayed or not when create new lead.'''
        self._log_keyword_start("Confirm Duplicate Message Is Displayed In New Modal")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1    Wait Until Element Is Visible     ${loc_block_duplicateMsg_cNewModal}    ${WAIT}    The duplicate message is not visible when create new lead.")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1", "Wait Until Element Is Visible", "${loc_block_duplicateMsg_cNewModal}", "${WAIT}", "The duplicate message is not visible when create new lead.")
        return None

    def confirm_specific_error_message_is_displayed_in_new_modal(self, message= None):
        '''Confirm Specific Error Message Is Displayed In New Modal - MIGRATED\nVerify whether the specific message is displayed or not when create new lead.\n*Arguments:*\n- ${message} - The required text of message.'''
        self._log_keyword_start("Confirm Specific Error Message Is Displayed In New Modal")
        self.set_var("message", message)
        self._log_step("${loc_text_alertMsg}    Replace String    ${locTemplate_text_alertMsg_cNewModal}    __TEXT__    ${message}")
        _result = self.run_step("Replace String", "${locTemplate_text_alertMsg_cNewModal}", "__TEXT__", "${message}")
        self.set_var("loc_text_alertMsg", _result)
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1    Wait Until Element Is Visible     ${loc_text_alertMsg}    ${WAIT}    The alert message '${message}' is not visible in the modal.")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1", "Wait Until Element Is Visible", "${loc_text_alertMsg}", "${WAIT}", "The alert message '${message}' is not visible in the modal.")
        return None

    def select_record_type_on_convert_lead_popup(self, option_name= None):
        '''Select Record Type On Convert Lead Popup - MIGRATED\nSelect the option of Record Typt dropdown.\n*Argument:*\n- ${option_name} - Text of option name.'''
        self._log_keyword_start("Select Record Type On Convert Lead Popup")
        self.set_var("option_name", option_name)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_recordTypeDropdown_cNewModal}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_recordTypeDropdown_cNewModal}", "${WAIT}")
        self._log_step("Click Element Using Javascript    ${loc_btn_recordTypeDropdown_cNewModal}")
        self.run_step("Click Element Using Javascript", "${loc_btn_recordTypeDropdown_cNewModal}")
        self._log_step("${loc_text_recordTypeOption_cNewModal}    Replace String    ${locTemplate_text_recordTypeOption_cNewModal}    __NAME__    ${option_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_recordTypeOption_cNewModal}", "__NAME__", "${option_name}")
        self.set_var("loc_text_recordTypeOption_cNewModal", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_text_recordTypeOption_cNewModal}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_recordTypeOption_cNewModal}", "${WAIT}")
        self._log_step("Click Element Using Javascript    ${loc_text_recordTypeOption_cNewModal}")
        self.run_step("Click Element Using Javascript", "${loc_text_recordTypeOption_cNewModal}")
        return None

    def upload_file_from_directory_in_new_modal(self, file_path= None):
        '''Upload File From Directory In New Modal - MIGRATED\nUpload file from directory in new modal.\n*Argument:*\n- ${file_path} - The full path of file to be uploaded.'''
        self._log_keyword_start("Upload File From Directory In New Modal")
        self.set_var("file_path", file_path)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_uploadFiles_cNewModal}    ${WAIT}    The upload file button is not visible in new modal.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_uploadFiles_cNewModal}", "${WAIT}", "The upload file button is not visible in new modal.")
        self._log_step("Choose File    ${loc_block_files_cNewModal}    ${file_path}")
        self.run_step("Choose File", "${loc_block_files_cNewModal}", "${file_path}")
        self._log_step("Sleep    3s    Wait for file uploaded.")
        self.run_step("Sleep", "3s", "Wait for file uploaded.")
        return None
