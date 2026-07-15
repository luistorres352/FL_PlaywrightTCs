from library.robot_resource_base import RobotResourceBase


class PageAddAttributes(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pAddAttributes = "xpath=//*[contains(@class,'pbTitle') and contains(.,'Add Attributes Page')]"
        self._variables["loc_text_header_pAddAttributes"] = self.__loc_text_header_pAddAttributes
        self.__loc_iframe_frame_pAddAttributes = "xpath=//iframe[@title='accessibility title' and @scrolling='yes']"
        self._variables["loc_iframe_frame_pAddAttributes"] = self.__loc_iframe_frame_pAddAttributes
        self.__locTemplate_block_fieldInSpecificSection_pAddAttributes = "xpath=(//div[./div[./h3[contains(.,'__SECTION__')]]]//th[contains(.,'__FIELD__')]/following-sibling::td)[__INDEX__]    # Replace __SECTION__ with section name, __FIELD__ with the field name and __INDEX__ with the ."
        self._variables["locTemplate_block_fieldInSpecificSection_pAddAttributes"] = self.__locTemplate_block_fieldInSpecificSection_pAddAttributes
        self.__locTemplate_input_fieldInSpecificSection_pAddAttributes = "${locTemplate_block_fieldInSpecificSection_pAddAttributes}//input"
        self._variables["locTemplate_input_fieldInSpecificSection_pAddAttributes"] = self.__locTemplate_input_fieldInSpecificSection_pAddAttributes
        self.__locTemplate_textarea_fieldInSpecificSection_pAddAttributes = "${locTemplate_block_fieldInSpecificSection_pAddAttributes}//textarea"
        self._variables["locTemplate_textarea_fieldInSpecificSection_pAddAttributes"] = self.__locTemplate_textarea_fieldInSpecificSection_pAddAttributes
        self.__locTemplate_dropdown_fieldInSpecificSection_pAddAttributes = "${locTemplate_block_fieldInSpecificSection_pAddAttributes}//select"
        self._variables["locTemplate_dropdown_fieldInSpecificSection_pAddAttributes"] = self.__locTemplate_dropdown_fieldInSpecificSection_pAddAttributes
        self.__locTemplate_option_fieldInSpecificSection_pAddAttributes = "${locTemplate_block_fieldInSpecificSection_pAddAttributes}//option"
        self._variables["locTemplate_option_fieldInSpecificSection_pAddAttributes"] = self.__locTemplate_option_fieldInSpecificSection_pAddAttributes
        self.__loc_btn_save_pAddAttributes = "xpath=//input[@value='Save']"
        self._variables["loc_btn_save_pAddAttributes"] = self.__loc_btn_save_pAddAttributes
        self.__locTemplate_block_section_pAddAttributes = "xpath=//div[@class='individualPalette']//div[contains(@title,'__TITLE__ Section')]/h3[text()='__TEXT__']  # Replace __TITLE__ and __TEXT__ with section hint title and name."
        self._variables["locTemplate_block_section_pAddAttributes"] = self.__locTemplate_block_section_pAddAttributes

    def verify_add_attributes_page_loaded(self):
        '''Verify Add Attributes Page Loaded - MIGRATED\nVerifies Add Attributes Page has loaded.'''
        self._log_keyword_start("Verify Add Attributes Page Loaded")
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pAddAttributes}    ${WAIT}    The Add Attributes Page has not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pAddAttributes}", "${WAIT}", "The Add Attributes Page has not loaded.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def select_add_attributes_frame(self):
        '''Select Add Attributes Frame - MIGRATED\nSelect frame for payment center page.'''
        self._log_keyword_start("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible      ${loc_iframe_frame_pAddAttributes}    ${WAIT}    The iframe is not visible on Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pAddAttributes}", "${WAIT}", "The iframe is not visible on Add Attributes Page.")
        self._log_step("Select Frame    ${loc_iframe_frame_pAddAttributes}")
        self.run_step("Select Frame", "${loc_iframe_frame_pAddAttributes}")
        return None

    def input_text_into_specific_field_under_specific_section_on_add_attributes_page(self, section= None, field= None, index= None, text= None):
        '''Input Text Into Specific Field Under Specific Section On Add Attributes Page - MIGRATED\nInput the specific text in specific field and section on the Add Attributes Page.\n*Arguments:*\n- ${section} - The section's name of the specific input box located.\n- ${field} - The field's name of the specific input box located.\n- ${index} - The index of the specific input box located.\n- ${text} - The text to be entered.'''
        self._log_keyword_start("Input Text Into Specific Field Under Specific Section On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("field", field)
        self.set_var("index", index)
        self.set_var("text", text)
        self._log_step("${input_field_pAddAttributes}    Set Variable    ${locTemplate_input_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        _result = self.run_step("Set Variable", "${locTemplate_input_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        self.set_var("input_field_pAddAttributes", _result)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${input_field_pAddAttributes}    ${WAIT}    The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${input_field_pAddAttributes}", "${WAIT}", "The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self._log_step("Input Text    ${input_field_pAddAttributes}    ${text}")
        self.run_step("Input Text", "${input_field_pAddAttributes}", "${text}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_text_into_specific_textarea_under_specific_section_on_add_attributes_page(self, section= None, field= None, index= None, text= None):
        '''Input Text Into Specific Textarea Under Specific Section On Add Attributes Page - MIGRATED\nInput the specific text in specific textarea of section on the Add Attributes Page.\n*Arguments:*\n- ${section} - The section's name of the specific input box located.\n- ${field} - The field's name of the specific input box located.\n- ${index} - The index of the specific input box located.\n- ${text} - The text to be entered.'''
        self._log_keyword_start("Input Text Into Specific Textarea Under Specific Section On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("field", field)
        self.set_var("index", index)
        self.set_var("text", text)
        self._log_step("${textarea_field_pAddAttributes}    Set Variable    ${locTemplate_textarea_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        _result = self.run_step("Set Variable", "${locTemplate_textarea_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        self.set_var("textarea_field_pAddAttributes", _result)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${textarea_field_pAddAttributes}    ${WAIT}    The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${textarea_field_pAddAttributes}", "${WAIT}", "The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self._log_step("Input Text    ${textarea_field_pAddAttributes}    ${text}")
        self.run_step("Input Text", "${textarea_field_pAddAttributes}", "${text}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_specific_dropdown_in_specific_field_and_section_on_add_attributes_page(self, section= None, field= None, index= None):
        '''Click Specific Dropdown In Specific Field And Section On Add Attributes Page - MIGRATED\nClick specific dropdown in specific field and section on the Add Attributes Page.\n*Arguments:*\n- ${section} - The section's name of the specific input box located.\n- ${field} - The field's name of the specific input box located.\n- ${index} - The index of the specific input box located.'''
        self._log_keyword_start("Click Specific Dropdown In Specific Field And Section On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("field", field)
        self.set_var("index", index)
        self._log_step("${block_field_pAddAttributes}    Set Variable    ${locTemplate_block_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        _result = self.run_step("Set Variable", "${locTemplate_block_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        self.set_var("block_field_pAddAttributes", _result)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${block_field_pAddAttributes}    ${WAIT}    The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${block_field_pAddAttributes}", "${WAIT}", "The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self._log_step("Click Element    ${block_field_pAddAttributes}")
        self.run_step("Click Element", "${block_field_pAddAttributes}")
        self._log_step("Wait Until Element Is Visible     ${locTemplate_dropdown_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}    ${WAIT}    The '${field}' in '${section}' dropdown is not opened.")
        self.run_step("Wait Until Element Is Visible", "${locTemplate_dropdown_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}", "${WAIT}", "The '${field}' in '${section}' dropdown is not opened.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_option_list_in_specific_field_and_section_on_add_attributes_page(self, section= None, field= None, index= None):
        '''Get Option List In Specific Field And Section On Add Attributes Page - MIGRATED\nReturns options as a list in specific field and section on the Add Attributes Page.\n*Arguments:*\n- ${section} - The section's name of the specific input box located.\n- ${field} - The field's name of the specific input box located.\n- ${index} - The index of the specific input box located.\n*Returns:*\n- ${optionList} - The list of options under the dropdown menu.'''
        self._log_keyword_start("Get Option List In Specific Field And Section On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("field", field)
        self.set_var("index", index)
        self._log_step("${option_field_pAddAttributes}    Set Variable    ${locTemplate_option_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        _result = self.run_step("Set Variable", "${locTemplate_option_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index}')}")
        self.set_var("option_field_pAddAttributes", _result)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${option_field_pAddAttributes}    ${WAIT}    The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${option_field_pAddAttributes}", "${WAIT}", "The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self._log_step("${count}    Get Element Count    ${option_field_pAddAttributes}")
        _result = self.run_step("Get Element Count", "${option_field_pAddAttributes}")
        self.set_var("count", _result)
        self._log_step("${optionList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("optionList", _result)
        self._log_step("FOR       ${num}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${num}", "IN RANGE", "1", "${count}+1")
        self._log_step("${text}    Get Text    ${option_field_pAddAttributes}\\[${num}]")
        _result = self.run_step("Get Text", "${option_field_pAddAttributes}\\[${num}]")
        self.set_var("text", _result)
        self._log_step("Run Keyword If    '${text}'!='--None--'    Append To List    ${optionList}    ${text}")
        self.run_step("Run Keyword If", "'${text}'!='--None--'", "Append To List", "${optionList}", "${text}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${optionList}")
        self.run_step("Return From Keyword", "${optionList}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_specific_option_in_specific_field_and_section_on_add_attributes_page(self, section= None, field= None, index_dropdown= None, index_option= None):
        '''Click Specific Option In Specific Field And Section On Add Attributes Page - MIGRATED\nClick specific dropdown in specific field and section on the Add Attributes Page.\n*Arguments:*\n- ${section} - The section's name of the specific input box located.\n- ${field} - The field's name of the specific input box located.\n- ${index_dropdown} - The index of the specific dropdown located.\n- ${index_option} - The index of option to be selected.'''
        self._log_keyword_start("Click Specific Option In Specific Field And Section On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("field", field)
        self.set_var("index_dropdown", index_dropdown)
        self.set_var("index_option", index_option)
        self._log_step("${option_field_pAddAttributes}    Set Variable    ${locTemplate_option_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index_dropdown}')}")
        _result = self.run_step("Set Variable", "${locTemplate_option_fieldInSpecificSection_pAddAttributes.replace('__SECTION__','${section}').replace('__FIELD__','${field}').replace('__INDEX__','${index_dropdown}')}")
        self.set_var("option_field_pAddAttributes", _result)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${option_field_pAddAttributes}\\[${index_option}]    ${WAIT}    The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${option_field_pAddAttributes}\\[${index_option}]", "${WAIT}", "The specific input box in the field '${field}' and section '${section}' is not visible one the Add Attributes Page.")
        self._log_step("Click Element    ${option_field_pAddAttributes}\\[${index_option}]")
        self.run_step("Click Element", "${option_field_pAddAttributes}\\[${index_option}]")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_save_button_on_add_attributes_page(self):
        '''Click Save Button On Add Attributes Page - MIGRATED\nClick Save button on the Add Attributes Page.'''
        self._log_keyword_start("Click Save Button On Add Attributes Page")
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pAddAttributes}    ${WAIT}    Save button is not visible on the Add Attributes Page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pAddAttributes}", "${WAIT}", "Save button is not visible on the Add Attributes Page.")
        self._log_step("Click Element    ${loc_btn_save_pAddAttributes}")
        self.run_step("Click Element", "${loc_btn_save_pAddAttributes}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def is_specific_section_expand_on_add_attributes_page(self, section= None, expandedtitle= "Hide"):
        '''Is Specific Section Expand On Add Attributes Page - MIGRATED\nReturns a boolean indicating whether the specific section expanded or not.\n*Argument(s):*\n- ${expandedTitle} - Expand section hint title text.\n- ${section} - The text of the section.\n*Returns:*\n- ${isExpand} - (Boolean) True if the given section expanded. False otherwise.'''
        self._log_keyword_start("Is Specific Section Expand On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("expandedtitle", expandedtitle)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("${loc_block_section_pAddAttributes}    Replace String    ${locTemplate_block_section_pAddAttributes}    __TITLE__    ${expandedTitle}")
        _result = self.run_step("Replace String", "${locTemplate_block_section_pAddAttributes}", "__TITLE__", "${expandedTitle}")
        self.set_var("loc_block_section_pAddAttributes", _result)
        self._log_step("${loc_block_section_pAddAttributes}    Replace String    ${loc_block_section_pAddAttributes}    __TEXT__    ${section}")
        _result = self.run_step("Replace String", "${loc_block_section_pAddAttributes}", "__TEXT__", "${section}")
        self.set_var("loc_block_section_pAddAttributes", _result)
        self._log_step("${isExpand}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_block_section_pAddAttributes}    ${WAIT}    The '${section}' section is not expanded on the Add Attributes page.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_block_section_pAddAttributes}", "${WAIT}", "The '${section}' section is not expanded on the Add Attributes page.")
        self.set_var("isExpand", _result)
        self._log_step("Return From Keyword    ${isExpand}")
        self.run_step("Return From Keyword", "${isExpand}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_specific_section_on_add_attributes_page(self, section= None, expandedtitle= "Show"):
        '''Click Specific Section On Add Attributes Page - MIGRATED\nClicks on the specific section to expand it.\n*Argument(s):*\n- ${expandedTitle} - Expand section hint title text.\n- ${section} - The text of the section.'''
        self._log_keyword_start("Click Specific Section On Add Attributes Page")
        self.set_var("section", section)
        self.set_var("expandedtitle", expandedtitle)
        self._log_step("Select Add Attributes Frame")
        self.run_step("Select Add Attributes Frame")
        self._log_step("${loc_block_section_pAddAttributes}    Replace String    ${locTemplate_block_section_pAddAttributes}    __TITLE__    ${expandedTitle}")
        _result = self.run_step("Replace String", "${locTemplate_block_section_pAddAttributes}", "__TITLE__", "${expandedTitle}")
        self.set_var("loc_block_section_pAddAttributes", _result)
        self._log_step("${loc_block_section_pAddAttributes}    Replace String    ${loc_block_section_pAddAttributes}    __TEXT__    ${section}")
        _result = self.run_step("Replace String", "${loc_block_section_pAddAttributes}", "__TEXT__", "${section}")
        self.set_var("loc_block_section_pAddAttributes", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_block_section_pAddAttributes}    ${WAIT}    The '${section}' section is not expanded on the Add Attributes page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_section_pAddAttributes}", "${WAIT}", "The '${section}' section is not expanded on the Add Attributes page.")
        self._log_step("Click Element    ${loc_block_section_pAddAttributes}")
        self.run_step("Click Element", "${loc_block_section_pAddAttributes}")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
