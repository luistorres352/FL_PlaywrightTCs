from library.robot_resource_base import RobotResourceBase


class PageAccountContactList(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_accountContactList_pAccountContactList = "css=.cIMX_AccountContactCreationCmp"
        self._variables["loc_block_accountContactList_pAccountContactList"] = self.__loc_block_accountContactList_pAccountContactList
        self.__locTemplate_input_field_pAccountContactList = "xpath=//tr[@class='cIMX_AccountContactCreationChild'][__INDEX__]/td//input[@name='__FIELD__']  # Replace __INDEX__ with chid account index and __FIELD__ with field name."
        self._variables["locTemplate_input_field_pAccountContactList"] = self.__locTemplate_input_field_pAccountContactList
        self.__locTemplate_dropdown_field_pAccountContactList = "xpath=//tr[@class='cIMX_AccountContactCreationChild'][__INDEX__]/td[.//span[text()='__DROPDOWN__']]//select  # Replace __INDEX__ with chid account index and __DROPDOWN__ with dropdown name."
        self._variables["locTemplate_dropdown_field_pAccountContactList"] = self.__locTemplate_dropdown_field_pAccountContactList
        self.__locTemplate_option_fieldSelected_pAccountContactList = "xpath=//tr[@class='cIMX_AccountContactCreationChild'][__INDEX__]/td[.//span[text()='__DROPDOWN__']]//select/option[@selected='selected']  # Replace __INDEX__ with chid account index and __DROPDOWN__ with dropdown name."
        self._variables["locTemplate_option_fieldSelected_pAccountContactList"] = self.__locTemplate_option_fieldSelected_pAccountContactList
        self.__locTemplate_button_specific_pAccountContactList = "xpath=//article[contains(@class,'cIMX_AccountContactCreationCmp')]//button[.='__BUTTON__']  # Replace __BUTTON__ with button text."
        self._variables["locTemplate_button_specific_pAccountContactList"] = self.__locTemplate_button_specific_pAccountContactList

    def verify_account_contact_list_page_loaded(self):
        '''Verify Account Contact List Page Loaded - MIGRATED\nVerifies the Account Contact List page loaded.'''
        self._log_keyword_start("Verify Account Contact List Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_block_accountContactList_pAccountContactList}    ${WAIT}    The Account Contact List page has not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_accountContactList_pAccountContactList}", "${WAIT}", "The Account Contact List page has not loaded.")
        return None

    def input_value_into_specific_field_on_account_contact_list_page(self, index= None, fieldname= None, value= None):
        '''Input Value Into Specific Field On Account Contact List Page - MIGRATED\nInput the value into given field on Account Contact List page.\n*Arguments:*\n- ${index} - The index of child account.\n- ${fieldName} - The field name in Account Contact List page.\n- ${value} - The value you want to entered.'''
        self._log_keyword_start("Input Value Into Specific Field On Account Contact List Page")
        self.set_var("index", index)
        self.set_var("fieldname", fieldname)
        self.set_var("value", value)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${loc_input_field_pAccountContactList}    Replace String    ${locTemplate_input_field_pAccountContactList}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_input_field_pAccountContactList}", "__INDEX__", "${index}")
        self.set_var("loc_input_field_pAccountContactList", _result)
        self._log_step("${loc_input_field}    Replace String    ${loc_input_field_pAccountContactList}    __FIELD__    ${fieldName}")
        _result = self.run_step("Replace String", "${loc_input_field_pAccountContactList}", "__FIELD__", "${fieldName}")
        self.set_var("loc_input_field", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_input_field}    ${WAIT}    The '${fieldName}' field is not visible in indedx '${index}' on Account Contact List page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_field}", "${WAIT}", "The '${fieldName}' field is not visible in indedx '${index}' on Account Contact List page.")
        self._log_step("Input Text    ${loc_input_field}    ${value}")
        self.run_step("Input Text", "${loc_input_field}", "${value}")
        return None

    def get_field_value_on_account_contact_list_page(self, index= None, fieldname= None):
        '''Get Field Value On Account Contact List Page - MIGRATED\nReturns the field value on Account Contact List page.\n*Arguments:*\n- ${index} - The index of child account.\n- ${fieldName} - The field name in Account Contact List page.\n*Returns:*\n- ${value} - The field value.'''
        self._log_keyword_start("Get Field Value On Account Contact List Page")
        self.set_var("index", index)
        self.set_var("fieldname", fieldname)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${loc_input_field_pAccountContactList}    Replace String    ${locTemplate_input_field_pAccountContactList}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_input_field_pAccountContactList}", "__INDEX__", "${index}")
        self.set_var("loc_input_field_pAccountContactList", _result)
        self._log_step("${loc_input_field}    Replace String    ${loc_input_field_pAccountContactList}    __FIELD__    ${fieldName}")
        _result = self.run_step("Replace String", "${loc_input_field_pAccountContactList}", "__FIELD__", "${fieldName}")
        self.set_var("loc_input_field", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_input_field}    ${WAIT}    The '${fieldName}' field is not visible in indedx '${index}' on Account Contact List page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_field}", "${WAIT}", "The '${fieldName}' field is not visible in indedx '${index}' on Account Contact List page.")
        self._log_step("${value}    Get Value    ${loc_input_field}")
        _result = self.run_step("Get Value", "${loc_input_field}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def select_option_for_specific_dropdown_on_account_contact_list_page(self, index= None, dropdown= None, option= None):
        '''Select Option For Specific Dropdown On Account Contact List Page - MIGRATED\nInput the value into given field on Account Contact List page.\n*Arguments:*\n- ${index} - The index of child account.\n- ${dropdown} - The dropdown name in Account Contact List page.\n- ${option} - The option you want to selected.'''
        self._log_keyword_start("Select Option For Specific Dropdown On Account Contact List Page")
        self.set_var("index", index)
        self.set_var("dropdown", dropdown)
        self.set_var("option", option)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${loc_dropdown_field_pAccountContactList}    Replace String    ${locTemplate_dropdown_field_pAccountContactList}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_field_pAccountContactList}", "__INDEX__", "${index}")
        self.set_var("loc_dropdown_field_pAccountContactList", _result)
        self._log_step("${loc_dropdown_field}    Replace String    ${loc_dropdown_field_pAccountContactList}    __DROPDOWN__    ${dropdown}")
        _result = self.run_step("Replace String", "${loc_dropdown_field_pAccountContactList}", "__DROPDOWN__", "${dropdown}")
        self.set_var("loc_dropdown_field", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_field}    ${WAIT}    The '${dropdown}' field is not visible on Account Contact List page.")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_field}", "${WAIT}", "The '${dropdown}' field is not visible on Account Contact List page.")
        self._log_step("Click Element    ${loc_dropdown_field}")
        self.run_step("Click Element", "${loc_dropdown_field}")
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Select From List By Value    ${loc_dropdown_field}    ${option}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Select From List By Value", "${loc_dropdown_field}", "${option}")
        return None

    def get_selected_option_of_specific_dropdown_on_account_contact_list_page(self, index= None, dropdown= None):
        '''Get Selected Option Of Specific Dropdown On Account Contact List Page - MIGRATED\nReturns the selected option of specific dropdown field.\n*Arguments:*\n- ${index} - The index of child account.\n- ${dropdown} - The dropdown name in Account Contact List page.\n*Returns:*\n- ${selectedOption} - The selected option of dropdown field.'''
        self._log_keyword_start("Get Selected Option Of Specific Dropdown On Account Contact List Page")
        self.set_var("index", index)
        self.set_var("dropdown", dropdown)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${loc_option_fieldSelected_pAccountContactList}    Replace String    ${locTemplate_option_fieldSelected_pAccountContactList}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_option_fieldSelected_pAccountContactList}", "__INDEX__", "${index}")
        self.set_var("loc_option_fieldSelected_pAccountContactList", _result)
        self._log_step("${loc_option_fieldSelected}    Replace String    ${loc_option_fieldSelected_pAccountContactList}    __DROPDOWN__    ${dropdown}")
        _result = self.run_step("Replace String", "${loc_option_fieldSelected_pAccountContactList}", "__DROPDOWN__", "${dropdown}")
        self.set_var("loc_option_fieldSelected", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_option_fieldSelected}    ${WAIT}    The '${dropdown}' field is not visible on Account Contact List page.")
        self.run_step("Wait Until Element Is Visible", "${loc_option_fieldSelected}", "${WAIT}", "The '${dropdown}' field is not visible on Account Contact List page.")
        self._log_step("${selectedOption}    Get Text    ${loc_option_fieldSelected}")
        _result = self.run_step("Get Text", "${loc_option_fieldSelected}")
        self.set_var("selectedOption", _result)
        self._log_step("Return From Keyword    ${selectedOption}")
        self.run_step("Return From Keyword", "${selectedOption}")
        return None

    def fill_out_specific_fields_on_account_contact_list_page(self, index= None, fields= None, values= None):
        '''Fill Out Specific Fields On Account Contact List Page - MIGRATED\nInput value to specific field with given on Account Contact List page.\n*Argument(s):*\n- ${index} - The index of child account.\n- ${fields} - The fields to be inputed.\n- ${values} - The text to be entered.'''
        self._log_keyword_start("Fill Out Specific Fields On Account Contact List Page")
        self.set_var("index", index)
        self.set_var("fields", fields)
        self.set_var("values", values)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${dropdownFields}    Create List    Opportunity Label    Modification Type")
        _result = self.run_step("Create List", "Opportunity Label", "Modification Type")
        self.set_var("dropdownFields", _result)
        self._log_step("${inputFields}    Create List    Account Name    Phone    Email    Contract Terms    Start Date")
        _result = self.run_step("Create List", "Account Name", "Phone", "Email", "Contract Terms", "Start Date")
        self.set_var("inputFields", _result)
        self._log_step("FOR    ${listIndex}    IN RANGE    len(@{fields})")
        self.run_step("FOR", "${listIndex}", "IN RANGE", "len(@{fields})")
        self._log_step("${value}    Get From Dictionary    ${values}    ${fields[${listIndex}]}")
        _result = self.run_step("Get From Dictionary", "${values}", "${fields[${listIndex}]}")
        self.set_var("value", _result)
        self._log_step("Run Keyword If    '${fields[${listIndex}]}' in ${dropdownFields}    Select Option For Specific Dropdown On Account Contact List Page    ${index}    ${fields[${listIndex}]}    ${value}    ELSE IF '${fields[${listIndex}]}' in ${inputFields} Input Value Into Specific Field On Account Contact List Page ${index} ${fields[${listIndex}]} ${value}")
        self.run_step("Run Keyword If", "'${fields[${listIndex}]}' in ${dropdownFields}", "Select Option For Specific Dropdown On Account Contact List Page", "${index}", "${fields[${listIndex}]}", "${value}", "ELSE IF '${fields[${listIndex}]}' in ${inputFields} Input Value Into Specific Field On Account Contact List Page ${index} ${fields[${listIndex}]} ${value}")
        self._log_step("END")
        self.run_step("END")
        return None

    def click_button_by_name_on_account_contact_list_page(self, button= None):
        '''Click Button By Name On Account Contact List Page - MIGRATED\nClicks on the button by name on Account Contact List page.\n*Argument(s):*\n- ${button} - The button name you want to click.'''
        self._log_keyword_start("Click Button By Name On Account Contact List Page")
        self.set_var("button", button)
        self._log_step("${loc_button_specific_pAccountContactList}    Replace String    ${locTemplate_button_specific_pAccountContactList}    __BUTTON__    ${button}")
        _result = self.run_step("Replace String", "${locTemplate_button_specific_pAccountContactList}", "__BUTTON__", "${button}")
        self.set_var("loc_button_specific_pAccountContactList", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_button_specific_pAccountContactList}    ${WAIT}    The '${button}' button is not visible on Account Contact List page.")
        self.run_step("Wait Until Element Is Visible", "${loc_button_specific_pAccountContactList}", "${WAIT}", "The '${button}' button is not visible on Account Contact List page.")
        self._log_step("Run Keyword And Ignore Error   Set Focus To Element    ${loc_button_specific_pAccountContactList}")
        self.run_step("Run Keyword And Ignore Error", "Set Focus To Element", "${loc_button_specific_pAccountContactList}")
        self._log_step("Click Element    ${loc_button_specific_pAccountContactList}")
        self.run_step("Click Element", "${loc_button_specific_pAccountContactList}")
        return None
