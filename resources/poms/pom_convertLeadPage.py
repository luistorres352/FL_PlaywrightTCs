from library.robot_resource_base import RobotResourceBase


class PomConvertLeadPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_subjectTextField = "xpath=//input[@id='tsk5_fu']"
        self._variables["loc_subjectTextField"] = self.__loc_subjectTextField
        self.__loc_todaysDateButton = "xpath=//span[@class='dateFormat']/a"
        self._variables["loc_todaysDateButton"] = self.__loc_todaysDateButton
        self.__loc_convertLead_convertButton = "css=input[value='Convert']"
        self._variables["loc_convertLead_convertButton"] = self.__loc_convertLead_convertButton
        self.__loc_dropdown_accountName_pConvertLead = "xpath=//tr[.//label[contains(text(),'Account Name')]]//select"
        self._variables["loc_dropdown_accountName_pConvertLead"] = self.__loc_dropdown_accountName_pConvertLead
        self.__loc_field_requiredFields_pConvertLead = "xpath=(//div[./div[contains(@class,'requiredBlock')]]/*[not(@type='hidden')][2])"
        self._variables["loc_field_requiredFields_pConvertLead"] = self.__loc_field_requiredFields_pConvertLead
        self.__loc_text_header_pConvertLead = "xpath=//h3[contains(text(),'Convert Lead')]"
        self._variables["loc_text_header_pConvertLead"] = self.__loc_text_header_pConvertLead
        self.__loc_noOpportunityCheckbox = "id=nooppti"
        self._variables["loc_noOpportunityCheckbox"] = self.__loc_noOpportunityCheckbox
        self.__locTemplate_block_convertedItem_pConvertLead = "xpath=//div[./div[.='__NAME__']][contains(@class,'entityPanel')]  # Replace __NAME__ with section name."
        self._variables["locTemplate_block_convertedItem_pConvertLead"] = self.__locTemplate_block_convertedItem_pConvertLead
        self.__locTemplate_text_checkedRadio_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//span[@class='slds-radio' and .//input[@checked=\"checked\"]]//span[@class='slds-form-element__label']"
        self._variables["locTemplate_text_checkedRadio_pConvertLead"] = self.__locTemplate_text_checkedRadio_pConvertLead
        self.__locTemplate_block_specificCheckBox_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//span[contains(text(),'__TEXT__')]    # Replace __TEXT__ with specific checkbox name."
        self._variables["locTemplate_block_specificCheckBox_pConvertLead"] = self.__locTemplate_block_specificCheckBox_pConvertLead
        self.__loc_text_accountSearch_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//input[@role='combobox']"
        self._variables["loc_text_accountSearch_pConvertLead"] = self.__loc_text_accountSearch_pConvertLead
        self.__loc_block_accountSearchList_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//div[@role='option']"
        self._variables["loc_block_accountSearchList_pConvertLead"] = self.__loc_block_accountSearchList_pConvertLead
        self.__loc_block_accountSearchListOptions_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//div[@role='listbox']//li//div[@title='__ACCOUNT__']    # Replace __ACCOUNT__ with account name."
        self._variables["loc_block_accountSearchListOptions_pConvertLead"] = self.__loc_block_accountSearchListOptions_pConvertLead
        self.__locTemplate_text_specificField_pConvertLead = "xpath=//div[.//span[.='__NAME__'] and contains(@class,'createPanelDetail')]//button[contains(@class,'slds-button')]   # Replace __NAME__ with field name."
        self._variables["locTemplate_text_specificField_pConvertLead"] = self.__locTemplate_text_specificField_pConvertLead
        self.__locTemplate_text_recordType_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//div[@class='recordType']"
        self._variables["locTemplate_text_recordType_pConvertLead"] = self.__locTemplate_text_recordType_pConvertLead
        self.__locTemplate_icon_expandSection_pConvertLead = "xpath=//a[.//span[.='__NAME__'] and contains(@class,'slds-button')]//span[@class='accordionIcon']"
        self._variables["locTemplate_icon_expandSection_pConvertLead"] = self.__locTemplate_icon_expandSection_pConvertLead
        self.__loc_btn_recordTypeDropdown_pConvertLead = "${locTemplate_block_convertedItem_pConvertLead}//div[@class='recordType']//a"
        self._variables["loc_btn_recordTypeDropdown_pConvertLead"] = self.__loc_btn_recordTypeDropdown_pConvertLead
        self.__locTemplate_text_recordTypeOption_pConvertLead = "xpath=//a[@role='option'][@title='__OPTION__']    # Replace __OPTION__ with option name."
        self._variables["locTemplate_text_recordTypeOption_pConvertLead"] = self.__locTemplate_text_recordTypeOption_pConvertLead

    def verify_convert_lead_page_loaded(self):
        '''Verify Convert Lead Page Loaded - MIGRATED\nVerifies Convert Lead Page loaded.'''
        self._log_keyword_start("Verify Convert Lead Page Loaded")
        self._log_step("wait until keyword succeeds    60s    1s    element should be visible    ${loc_text_header_pConvertLead}")
        self.run_step("wait until keyword succeeds", "60s", "1s", "element should be visible", "${loc_text_header_pConvertLead}")
        return None

    def input_subject_text(self, subject= None):
        '''Input Subject Text - MIGRATED\nInputs the subject text in the Convert Lead page.\nArguments:\n| ${subject} | The subject input text. |'''
        self._log_keyword_start("Input Subject Text")
        self.set_var("subject", subject)
        self._log_step("wait until element is visible    ${loc_subjectTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_subjectTextField}", "${WAIT}")
        self._log_step("input text    ${loc_subjectTextField}    ${subject}")
        self.run_step("input text", "${loc_subjectTextField}", "${subject}")
        return None

    def input_opportunity_name(self, opportunityname= None):
        '''Input Opportunity Name - MIGRATED\nInputs Opportunity Name that will be created.\nArguments:\n| ${opportunityName} | Give any Opportunity Name |'''
        self._log_keyword_start("Input Opportunity Name")
        self.set_var("opportunityname", opportunityname)
        self._log_step("wait until element is visible    ${loc_opportunityNameTextField}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_opportunityNameTextField}", "${WAIT}")
        self._log_step("input text    ${loc_opportunityNameTextField}    ${opportunityName}")
        self.run_step("input text", "${loc_opportunityNameTextField}", "${opportunityName}")
        return None

    def click_todays_date_btn(self):
        '''Click Todays Date Btn - MIGRATED\nFills in the Due Date field by clicking the Today's Date button.'''
        self._log_keyword_start("Click Todays Date Btn")
        self._log_step("wait until element is visible    ${loc_todaysDateButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_todaysDateButton}", "${WAIT}")
        self._log_step("click element    ${loc_todaysDateButton}")
        self.run_step("click element", "${loc_todaysDateButton}")
        return None

    def click_convert_btn_in_convert_lead(self):
        '''Click Convert Btn In Convert Lead - MIGRATED\nClicks on the Convert Button In Convert Lead Page'''
        self._log_keyword_start("Click Convert Btn In Convert Lead")
        self._log_step("wait until element is visible    ${loc_convertLead_convertButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_convertLead_convertButton}", "${WAIT}")
        self._log_step("${css}    Remove String    ${loc_convertLead_convertButton}    css=")
        _result = self.run_step("Remove String", "${loc_convertLead_convertButton}", "css=")
        self.set_var("css", _result)
        self._log_step("Execute Javascript    document.querySelector(\"${css}\").click();")
        self.run_step("Execute Javascript", "document.querySelector(\"${css}\").click();")
        self._log_step("Comment    Click Element    ${loc_convertLead_convertButton}")
        self.run_step("Comment", "Click Element", "${loc_convertLead_convertButton}")
        self._log_step("sleep    5s    # Allow time for Convert to go through")
        self.run_step("sleep", "5s", "# Allow time for Convert to go through")
        return None

    def get_account_name_on_convert_lead_page(self):
        '''Get Account Name On Convert Lead Page - MIGRATED\nReturns account name on convert lead page\n*Returns:*\n- ${name} - Account name'''
        self._log_keyword_start("Get Account Name On Convert Lead Page")
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_accountName_pConvertLead}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_accountName_pConvertLead}", "${WAIT}")
        self._log_step("${name}    Get Text    ${loc_dropdown_accountName_pConvertLead}/option")
        _result = self.run_step("Get Text", "${loc_dropdown_accountName_pConvertLead}/option")
        self.set_var("name", _result)
        self._log_step("Return From Keyword    ${name}")
        self.run_step("Return From Keyword", "${name}")
        return None

    def are_required_fields_prefilled_on_convert_lead_page(self):
        '''Are Required Fields Prefilled On Convert Lead Page - MIGRATED\nReturns boolean whether required fields are prefilled on convert lead page\n*Returns:*\n- ${areFilled} - Fields prefilled or not'''
        self._log_keyword_start("Are Required Fields Prefilled On Convert Lead Page")
        self._log_step("Wait Until Element Is Visible    ${loc_field_requiredFields_pConvertLead}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_field_requiredFields_pConvertLead}", "${WAIT}")
        self._log_step("${count}    Get Element Count    ${loc_field_requiredFields_pConvertLead}")
        _result = self.run_step("Get Element Count", "${loc_field_requiredFields_pConvertLead}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    2    ${count} + 1")
        self.run_step("FOR", "${index}", "IN RANGE", "2", "${count} + 1")
        self._log_step("${value}    Get Element Attribute    ${loc_field_requiredFields_pConvertLead}\\[${index}]    value")
        _result = self.run_step("Get Element Attribute", "${loc_field_requiredFields_pConvertLead}\\[${index}]", "value")
        self.set_var("value", _result)
        self._log_step("${isFilled}    Run Keyword And Return Status    Should Not Be Empty    ${value}")
        _result = self.run_step("Run Keyword And Return Status", "Should Not Be Empty", "${value}")
        self.set_var("isFilled", _result)
        self._log_step("Return From Keyword If    \"${isFilled}\" == \"${False}\"    ${False}")
        self.run_step("Return From Keyword If", "\"${isFilled}\" == \"${False}\"", "${False}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${True}")
        self.run_step("Return From Keyword", "${True}")
        return None

    def set_no_opportunity_checkbox(self, state= None):
        '''Set No Opportunity Checkbox - MIGRATED\nSets the checkbox below the opportunity name to the state that is passed in.\nArguments:\n${state} - Either "checked" or "unchecked". Denotes whether the checkbox should be checked or unchecked.'''
        self._log_keyword_start("Set No Opportunity Checkbox")
        self.set_var("state", state)
        self._log_step("Wait Until Element Is Visible    ${loc_noOpportunityCheckbox}")
        self.run_step("Wait Until Element Is Visible", "${loc_noOpportunityCheckbox}")
        self._log_step("${currentState}=    Run Keyword and Return Status    Checkbox Should Be Selected    ${loc_noOpportunityCheckbox}")
        _result = self.run_step("Run Keyword and Return Status", "Checkbox Should Be Selected", "${loc_noOpportunityCheckbox}")
        self.set_var("currentState", _result)
        self._log_step("Run Keyword If    ${currentState} and \"${state}\" == \"unchecked\"    Unselect Checkbox    ${loc_noOpportunityCheckbox}")
        self.run_step("Run Keyword If", "${currentState} and \"${state}\" == \"unchecked\"", "Unselect Checkbox", "${loc_noOpportunityCheckbox}")
        self._log_step("Run Keyword If    not(${currentState}) and \"${state}\" == \"checked\"    Select Checkbox    ${loc_noOpportunityCheckbox}")
        self.run_step("Run Keyword If", "not(${currentState}) and \"${state}\" == \"checked\"", "Select Checkbox", "${loc_noOpportunityCheckbox}")
        return None

    def confirm_field_with_specific_value_is_displayed_on_convert_lead_page(self, txt_field= None, txt_value= None):
        '''Confirm Field With Specific Value Is Displayed On Convert Lead Page - MIGRATED\nVerify the field with specific value is displayed or not.\n*Arguments:*\n- ${txt_field} - Text of field name.\n- ${txt_value} - Text of field value.'''
        self._log_keyword_start("Confirm Field With Specific Value Is Displayed On Convert Lead Page")
        self.set_var("txt_field", txt_field)
        self.set_var("txt_value", txt_value)
        self._log_step("${text_fieldWithValue_cDetails}    Replace String    ${locTemplate_text_fieldWithValue_cDetails}    __NAME__    ${txt_field}")
        _result = self.run_step("Replace String", "${locTemplate_text_fieldWithValue_cDetails}", "__NAME__", "${txt_field}")
        self.set_var("text_fieldWithValue_cDetails", _result)
        self._log_step("${loc_text_fieldWithValue}    Replace String    ${text_fieldWithValue_cDetails}    __VALUE__    ${txt_value}")
        _result = self.run_step("Replace String", "${text_fieldWithValue_cDetails}", "__VALUE__", "${txt_value}")
        self.set_var("loc_text_fieldWithValue", _result)
        self._log_step("Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${loc_text_fieldWithValue}    ${WAIT}    The '${txt_value}' value of '${txt_field}' field is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_text_fieldWithValue}", "${WAIT}", "The '${txt_value}' value of '${txt_field}' field is not visible.")
        return None

    def confirm_specific_block_by_name_is_displayed_on_convert_lead_page(self, txt_name= None):
        '''Confirm Specific Block By Name Is Displayed On Convert Lead Page - MIGRATED\nVerify whether the block with given is displayed on convert lead page or not for WebMD.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Block By Name Is Displayed On Convert Lead Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_convertedItem_pConvertLead}    Replace String    ${locTemplate_block_convertedItem_pConvertLead}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_convertedItem_pConvertLead}", "__NAME__", "${txt_name}")
        self.set_var("block_convertedItem_pConvertLead", _result)
        self._log_step("Wait Until Element Is Visible     ${block_convertedItem_pConvertLead}    ${WAIT}    The '${txt_name}' block is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_convertedItem_pConvertLead}", "${WAIT}", "The '${txt_name}' block is not visible.")
        return None

    def get_the_checked_radio_by_name_on_convert_lead_page(self, section_name= None):
        '''Get The Checked Radio By Name On Convert Lead Page - MIGRATED\nReturns the text of checked radio by name on convert lead page for WebMD .\n*Argument:*\n- ${section_name} - The name of section.\n*Returns:*\n- ${txt_radio} - The text of checked radio.'''
        self._log_keyword_start("Get The Checked Radio By Name On Convert Lead Page")
        self.set_var("section_name", section_name)
        self._log_step("${block_checkedRadiopConvertLead}    Replace String    ${locTemplate_text_checkedRadio_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_checkedRadio_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("block_checkedRadiopConvertLead", _result)
        self._log_step("${isVisible}=    Run Keyword And Return Status    Wait Until Element Is Visible     ${block_checkedRadiopConvertLead}    ${WAIT}    The checked radio button is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${block_checkedRadiopConvertLead}", "${WAIT}", "The checked radio button is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible}    ${FALSE}")
        self.run_step("Return From Keyword If", "not ${isVisible}", "${FALSE}")
        self._log_step("${txt_radio}    Get Text    ${block_checkedRadiopConvertLead}")
        _result = self.run_step("Get Text", "${block_checkedRadiopConvertLead}")
        self.set_var("txt_radio", _result)
        self._log_step("Return From Keyword    ${txt_radio}")
        self.run_step("Return From Keyword", "${txt_radio}")
        return None

    def check_the_radio_by_name_on_convert_lead_page(self, section_name= None, checkbox_name= None):
        '''Check The Radio By Name On Convert Lead Page - MIGRATED\nCheck The Radio By Name On Convert Lead Page.\n*Argument:*\n- ${section_name} - The name of section.\n- ${checkbox_name} - The name of checkbox.'''
        self._log_keyword_start("Check The Radio By Name On Convert Lead Page")
        self.set_var("section_name", section_name)
        self.set_var("checkbox_name", checkbox_name)
        self._log_step("${block_specificCheckBox}    Replace String    ${locTemplate_block_specificCheckBox_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_specificCheckBox_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("block_specificCheckBox", _result)
        self._log_step("${block_specificCheckBox}    Replace String    ${block_specificCheckBox}    __TEXT__    ${checkbox_name}")
        _result = self.run_step("Replace String", "${block_specificCheckBox}", "__TEXT__", "${checkbox_name}")
        self.set_var("block_specificCheckBox", _result)
        self._log_step("Wait Until Element Is Visible     ${block_specificCheckBox}    ${WAIT}    The checkbox is not visible On Convert Lead Page.")
        self.run_step("Wait Until Element Is Visible", "${block_specificCheckBox}", "${WAIT}", "The checkbox is not visible On Convert Lead Page.")
        self._log_step("Click Element    ${block_specificCheckBox}")
        self.run_step("Click Element", "${block_specificCheckBox}")
        return None

    def input_text_into_account_search_box_on_convert_lead_page(self, section_name= None, text= None):
        '''Input Text Into Account Search Box On Convert Lead Page - MIGRATED\nInput text into search box On Convert Lead Page.\n*Arguments:*\n- ${section_name} - The name of section.\n- ${text}- Search text.'''
        self._log_keyword_start("Input Text Into Account Search Box On Convert Lead Page")
        self.set_var("section_name", section_name)
        self.set_var("text", text)
        self._log_step("${text_accountSearch}    Replace String    ${loc_text_accountSearch_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${loc_text_accountSearch_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("text_accountSearch", _result)
        self._log_step("Wait Until Element Is Visible     ${text_accountSearch}    ${WAIT}    The Account Search Box is not visible On Convert Lead Page.")
        self.run_step("Wait Until Element Is Visible", "${text_accountSearch}", "${WAIT}", "The Account Search Box is not visible On Convert Lead Page.")
        self._log_step("Input Text    ${text_accountSearch}    ${text}")
        self.run_step("Input Text", "${text_accountSearch}", "${text}")
        return None

    def select_an_account_in_account_list_on_convert_lead_page(self, section_name= None, accountname= None):
        '''Select An Account In Account List On Convert Lead Page - MIGRATED\nSelect An Account In Account List On Convert Lead Page.\n*Arguments:*\n- ${section_name} - The name of section.\n- ${accountName}- The account name.'''
        self._log_keyword_start("Select An Account In Account List On Convert Lead Page")
        self.set_var("section_name", section_name)
        self.set_var("accountname", accountname)
        self._log_step("${block_accountSearchList}    Replace String    ${loc_block_accountSearchList_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${loc_block_accountSearchList_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("block_accountSearchList", _result)
        self._log_step("Wait Until Element Is Visible     ${block_accountSearchList}    ${WAIT}    The account search dropdown is not visible On Convert Lead Page.")
        self.run_step("Wait Until Element Is Visible", "${block_accountSearchList}", "${WAIT}", "The account search dropdown is not visible On Convert Lead Page.")
        self._log_step("${block_accountSearchListOptions}    Replace String    ${loc_block_accountSearchListOptions_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${loc_block_accountSearchListOptions_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("block_accountSearchListOptions", _result)
        self._log_step("${block_accountSearchListOptions}    Replace String    ${block_accountSearchListOptions}    __ACCOUNT__    ${accountName}")
        _result = self.run_step("Replace String", "${block_accountSearchListOptions}", "__ACCOUNT__", "${accountName}")
        self.set_var("block_accountSearchListOptions", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    1    Wait Until Element Is Visible     ${block_accountSearchListOptions}    ${WAIT}    The account search dropdown option is not visible On Convert Lead Page.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1", "Wait Until Element Is Visible", "${block_accountSearchListOptions}", "${WAIT}", "The account search dropdown option is not visible On Convert Lead Page.")
        self._log_step("Click Element    ${block_accountSearchListOptions}")
        self.run_step("Click Element", "${block_accountSearchListOptions}")
        return None

    def get_field_value_by_name_on_convert_lead_page(self, txt_name= None):
        '''Get Field Value By Name On Convert Lead Page - MIGRATED\nGet the text of specific field by name on convert lead page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${value} - The text of field value.'''
        self._log_keyword_start("Get Field Value By Name On Convert Lead Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${txt_deatilsField}    Replace String    ${locTemplate_text_specificField_pConvertLead}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_specificField_pConvertLead}", "__NAME__", "${txt_name}")
        self.set_var("txt_deatilsField", _result)
        self._log_step("${status} =    Run Keyword And Return Status    Wait Until Keyword Succeeds     2m    2s    Page Should Contain Element     ${txt_deatilsField}    The value of '${txt_name}' is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Page Should Contain Element", "${txt_deatilsField}", "The value of '${txt_name}' is not visible.")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}     Return From Keyword    ${EMPTY}")
        self.run_step("Run Keyword If", "not ${status}", "Return From Keyword", "${EMPTY}")
        self._log_step("Scroll To Element    ${txt_deatilsField}    false")
        self.run_step("Scroll To Element", "${txt_deatilsField}", "false")
        self._log_step("${txt_value}    Wait Until Keyword Succeeds     2m    2s    Get Element Attribute    ${txt_deatilsField}    title")
        _result = self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Get Element Attribute", "${txt_deatilsField}", "title")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value.strip()}")
        self.run_step("Return From Keyword", "${txt_value.strip()}")
        return None

    def get_value_for_specific_field_list_on_convert_lead_page(self, fieldlist= None):
        '''Get Value For Specific Field List On Convert Lead Page - MIGRATED\nGet the text of specific field by name on convert lead page.\n*Argument:*\n- @{fieldList} - List of field name.\n*Returns:*\n- ${valueList} - The list of field value.'''
        self._log_keyword_start("Get Value For Specific Field List On Convert Lead Page")
        self.set_var("fieldlist", fieldlist)
        self._log_step("${valueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("valueList", _result)
        self._log_step("FOR    ${item}    IN    @{fieldList}")
        self.run_step("FOR", "${item}", "IN", "@{fieldList}")
        self._log_step("${value}    Get Field Value By Name On Convert Lead Page    ${item}")
        _result = self.run_step("Get Field Value By Name On Convert Lead Page", "${item}")
        self.set_var("value", _result)
        self._log_step("Append To List    ${valueList}    ${value}")
        self.run_step("Append To List", "${valueList}", "${value}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${valueList}")
        self.run_step("Return From Keyword", "${valueList}")
        return None

    def get_the_record_type_by_name_on_convert_lead_page(self, section_name= None):
        '''Get The Record Type By Name On Convert Lead Page - MIGRATED\nReturns the text of record type by name on convert lead page for WebMD .\n*Argument:*\n- ${section_name} - The name of section.\n*Returns:*\n- ${txt_recordType} - The text of record type.'''
        self._log_keyword_start("Get The Record Type By Name On Convert Lead Page")
        self.set_var("section_name", section_name)
        self._log_step("${block_RecordTypepConvertLead}    Replace String    ${locTemplate_text_recordType_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_recordType_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("block_RecordTypepConvertLead", _result)
        self._log_step("Wait Until Element Is Visible     ${block_RecordTypepConvertLead}    ${WAIT}    The record type is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_RecordTypepConvertLead}", "${WAIT}", "The record type is not visible.")
        self._log_step("${txt_recordType}    Get Text    ${block_RecordTypepConvertLead}")
        _result = self.run_step("Get Text", "${block_RecordTypepConvertLead}")
        self.set_var("txt_recordType", _result)
        self._log_step("Return From Keyword    ${txt_recordType}")
        self.run_step("Return From Keyword", "${txt_recordType}")
        return None

    def expand_specific_section_on_convert_lead_page(self, section_name= None):
        '''Expand Specific Section On Convert Lead Page - MIGRATED\nReturns the text of record type by name on convert lead page for WebMD .\n*Argument:*\n- ${section_name} - The name of section.'''
        self._log_keyword_start("Expand Specific Section On Convert Lead Page")
        self.set_var("section_name", section_name)
        self._log_step("${icon_expandSection}    Replace String    ${locTemplate_icon_expandSection_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${locTemplate_icon_expandSection_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("icon_expandSection", _result)
        self._log_step("Wait Until Element Is Visible     ${icon_expandSection}    ${WAIT}    The '${section_name}' expand icon is not visible.")
        self.run_step("Wait Until Element Is Visible", "${icon_expandSection}", "${WAIT}", "The '${section_name}' expand icon is not visible.")
        self._log_step("Scroll To Element    ${icon_expandSection}    false")
        self.run_step("Scroll To Element", "${icon_expandSection}", "false")
        self._log_step("Click Element    ${icon_expandSection}")
        self.run_step("Click Element", "${icon_expandSection}")
        return None

    def select_specific_section_record_type_on_convert_lead_popup(self, section_name= None, option_name= None):
        '''Select Specific Section Record Type On Convert Lead Popup - MIGRATED\nSelect the option of Record Typt dropdown.\n*Argument:*\n- ${section_name} - The name of section.\n- ${option_name} - Text of option name.'''
        self._log_keyword_start("Select Specific Section Record Type On Convert Lead Popup")
        self.set_var("section_name", section_name)
        self.set_var("option_name", option_name)
        self._log_step("${btn_recordTypeDropdown}    Replace String    ${loc_btn_recordTypeDropdown_pConvertLead}    __NAME__    ${section_name}")
        _result = self.run_step("Replace String", "${loc_btn_recordTypeDropdown_pConvertLead}", "__NAME__", "${section_name}")
        self.set_var("btn_recordTypeDropdown", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_recordTypeDropdown}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${btn_recordTypeDropdown}", "${WAIT}")
        self._log_step("Click Element    ${btn_recordTypeDropdown}")
        self.run_step("Click Element", "${btn_recordTypeDropdown}")
        self._log_step("${text_recordTypeOption}    Replace String    ${locTemplate_text_recordTypeOption_pConvertLead}    __OPTION__    ${option_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_recordTypeOption_pConvertLead}", "__OPTION__", "${option_name}")
        self.set_var("text_recordTypeOption", _result)
        self._log_step("Wait Until Element Is Visible    ${text_recordTypeOption}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${text_recordTypeOption}", "${WAIT}")
        self._log_step("Click Element    ${text_recordTypeOption}")
        self.run_step("Click Element", "${text_recordTypeOption}")
        return None
