from library.robot_resource_base import RobotResourceBase


class ComponentCreateLeadModal(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_dropdown_specifcField_cCreateLeadModal = "xpath=//label[normalize-space(text())='__NAME__']/ancestor::div[contains(@part, 'combobox')]//*[self::input or self::button][@role='combobox']      # Replace __NAME__ with dropdown name."
        self._variables["locTemplate_dropdown_specifcField_cCreateLeadModal"] = self.__locTemplate_dropdown_specifcField_cCreateLeadModal
        self.__locTemplate_link_option_cCreateLeadModal = "xpath=//records-record-layout-item[@field-label='__NAME__']//div[contains(@id,'dropdown-element')]//span[@title='__Option__'] | //div[@aria-label='__NAME__'][contains(@id,'dropdown-element')]//span[@title='__Option__']   # Replace __NAME__ with dropdown name, __Option__ with option name."
        self._variables["locTemplate_link_option_cCreateLeadModal"] = self.__locTemplate_link_option_cCreateLeadModal
        self.__locTemplate_input_checkBox_cCreateLeadModal = "xpath=//span[contains(@class,'slds-checkbox_standalone')]/input[contains(@id,'checkbox') and contains(@name,'__NAME__')]  # Replace __NAME__ with checkbox name."
        self._variables["locTemplate_input_checkBox_cCreateLeadModal"] = self.__locTemplate_input_checkBox_cCreateLeadModal

    def click_dropdown_by_name_in_create_lead_modal(self, txt_name= None):
        '''Click Dropdown By Name In Create Lead Modal - MIGRATED\nClick specific dropdown by name in Create Lead modal.\n*Argument:*\n- ${txt_name} - Text of dropdown name.'''
        self._log_keyword_start("Click Dropdown By Name In Create Lead Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${dropdown_specifcField_cCreateLeadModal}    Replace String    ${locTemplate_dropdown_specifcField_cCreateLeadModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcField_cCreateLeadModal}", "__NAME__", "${txt_name}")
        self.set_var("dropdown_specifcField_cCreateLeadModal", _result)
        self._log_step("Wait Until Element Is Visible     ${dropdown_specifcField_cCreateLeadModal}    ${WAIT}    The '${txt_name}' dropdown is not visible.")
        self.run_step("Wait Until Element Is Visible", "${dropdown_specifcField_cCreateLeadModal}", "${WAIT}", "The '${txt_name}' dropdown is not visible.")
        self._log_step("Scroll To Element    ${dropdown_specifcField_cCreateLeadModal}    top")
        self.run_step("Scroll To Element", "${dropdown_specifcField_cCreateLeadModal}", "top")
        self._log_step("sleep   2s")
        self.run_step("sleep", "2s")
        self._log_step("Click Element Using Javascript    ${dropdown_specifcField_cCreateLeadModal}")
        self.run_step("Click Element Using Javascript", "${dropdown_specifcField_cCreateLeadModal}")
        return None

    def click_option_by_name_in_create_lead_modal(self, option_name= None, txt_name= None):
        '''Click Option By Name In Create Lead Modal - MIGRATED\nClick specific option by name in Create Lead modal.\n*Argument:*\n- ${option_name} - Text of option name.\n- ${txt_name} - Text of dropdown name.'''
        self._log_keyword_start("Click Option By Name In Create Lead Modal")
        self.set_var("option_name", option_name)
        self.set_var("txt_name", txt_name)
        self._log_step("${link_optionDropdown_cCreateLeadModal}    Replace String    ${locTemplate_link_option_cCreateLeadModal}    __Option__    ${option_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_option_cCreateLeadModal}", "__Option__", "${option_name}")
        self.set_var("link_optionDropdown_cCreateLeadModal", _result)
        self._log_step("${link_option_cCreateLeadModal}    Replace String    ${link_optionDropdown_cCreateLeadModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${link_optionDropdown_cCreateLeadModal}", "__NAME__", "${txt_name}")
        self.set_var("link_option_cCreateLeadModal", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Page Should Contain Element     ${link_option_cCreateLeadModal}    The '${txt_name}' option is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Page Should Contain Element", "${link_option_cCreateLeadModal}", "The '${txt_name}' option is not visible.")
        self._log_step("Scroll To Element    ${link_option_cCreateLeadModal}")
        self.run_step("Scroll To Element", "${link_option_cCreateLeadModal}")
        self._log_step("Click Element Using Javascript    ${link_option_cCreateLeadModal}")
        self.run_step("Click Element Using Javascript", "${link_option_cCreateLeadModal}")
        self._log_step("Sleep    5s    Wait the option selected.")
        self.run_step("Sleep", "5s", "Wait the option selected.")
        return None

    def select_option_under_dropdown_in_create_lead_modal(self, txt_dropdown= None, txt_option= None):
        '''Select Option Under Dropdown In Create Lead Modal - MIGRATED\nSelect specific option under the dropdown in Create Lead modal.\n*Argument:*\n- ${txt_dropdown} - Text of dropdown name.\n- ${txt_option} - Text of option name.'''
        self._log_keyword_start("Select Option Under Dropdown In Create Lead Modal")
        self.set_var("txt_dropdown", txt_dropdown)
        self.set_var("txt_option", txt_option)
        self._log_step("Click Dropdown By Name In Create Lead Modal    ${txt_dropdown}")
        self.run_step("Click Dropdown By Name In Create Lead Modal", "${txt_dropdown}")
        self._log_step("Click Option By Name In Create Lead Modal    ${txt_option}    ${txt_dropdown}")
        self.run_step("Click Option By Name In Create Lead Modal", "${txt_option}", "${txt_dropdown}")
        return None

    def search_result_in_create_lead_modal(self, fieldname= None, searchtxt= None):
        '''Search Result In Create Lead Modal - MIGRATED\nSearch and select result in new modal.\n*Argument:*\n- ${fieldName} - Text of field name.\n- ${searchTxt} - Text to be searched.'''
        self._log_keyword_start("Search Result In Create Lead Modal")
        self.set_var("fieldname", fieldname)
        self.set_var("searchtxt", searchtxt)
        self._log_step("Input Value To Specific Field By Name In New Modal    ${fieldName}   ${searchTxt}")
        self.run_step("Input Value To Specific Field By Name In New Modal", "${fieldName}", "${searchTxt}")
        self._log_step("Sleep    2s    Wait text inputted.")
        self.run_step("Sleep", "2s", "Wait text inputted.")
        self._log_step("Click Input Box By Field Name In New Modal    ${fieldName}")
        self.run_step("Click Input Box By Field Name In New Modal", "${fieldName}")
        self._log_step("Click Search Button In New Modal    ${fieldName}")
        self.run_step("Click Search Button In New Modal", "${fieldName}")
        self._log_step("Sleep    2s    Wait popup loaded.")
        self.run_step("Sleep", "2s", "Wait popup loaded.")
        self._log_step("Click Result Link By Index In New Modal")
        self.run_step("Click Result Link By Index In New Modal")
        return None

    def fill_out_specific_fields_in_create_lead_modal(self, fields= None, values= None):
        '''Fill Out Specific Fields In Create Lead Modal - MIGRATED\nInput value to specific field with given on new modal.\n*Argument(s):*\n- ${fields} - The fields to be inputed.\n- ${values} - The text to be entered.'''
        self._log_keyword_start("Fill Out Specific Fields In Create Lead Modal")
        self.set_var("fields", fields)
        self.set_var("values", values)
        dropdown_fields = [
            "Payment Type",
            "Bank Account Type",
            "Country",
            "Lead Source",
            "Brand",
            "Market",
            "Expertise",
            "Card Type",
            "Card Expiration Month",
            "Card Expiration Year",
            "Stage Modification Type Originating BU",
        ]
        env = str(self.get_var("ENVIRONMENT", "")).lower()
        if env == "qa2":
            dropdown_fields.append("State/Province")
        if env == "qa":
            dropdown_fields.append("State")

        textarea_fields = ["Street", "Street Address 1", "Mailing Street"]

        field_list = list(fields) if isinstance(fields, (list, tuple)) else []
        value_map = values if isinstance(values, dict) else {}

        for field_name in field_list:
            value = value_map.get(field_name)
            if field_name in dropdown_fields:
                self.run_step("Select Option Under Dropdown In Create Lead Modal", field_name, value)
            elif field_name in textarea_fields:
                self.run_step("Input Value To Textarea Field By Name In New Modal", field_name, value)
            elif field_name == "Email":
                self.run_step("Input Value To Email In New Modal", value)
            elif field_name == "Payment Gateway":
                self.run_step("Search Result In Create Lead Modal", field_name, value)
            else:
                self.run_step("Input Value To Specific Field By Name In New Modal", field_name, value)
        return None

    def click_checkbox_by_name_in_create_lead_modal(self, txt_name= None):
        '''Click Checkbox By Name In Create Lead Modal - MIGRATED\nClick the checkbox by name with given on create lead modal.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Checkbox By Name In Create Lead Modal")
        self.set_var("txt_name", txt_name)
        self._log_step("${input_checkBox_cCreateLeadModal}    Replace String    ${locTemplate_input_checkBox_cCreateLeadModal}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_input_checkBox_cCreateLeadModal}", "__NAME__", "${txt_name}")
        self.set_var("input_checkBox_cCreateLeadModal", _result)
        self._log_step("Scroll To Element    ${input_checkBox_cCreateLeadModal}")
        self.run_step("Scroll To Element", "${input_checkBox_cCreateLeadModal}")
        self._log_step("Wait Until Keyword Succeeds    2m    1    Page Should Contain Element     ${input_checkBox_cCreateLeadModal}    The '${txt_name}' option is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Page Should Contain Element", "${input_checkBox_cCreateLeadModal}", "The '${txt_name}' option is not visible.")
        self._log_step("Click Element Using Javascript    ${input_checkBox_cCreateLeadModal}")
        self.run_step("Click Element Using Javascript", "${input_checkBox_cCreateLeadModal}")
        return None
