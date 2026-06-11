from library.robot_resource_base import RobotResourceBase


class PageOpportunityDetail(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_btn_footer_pOpportunityDetail = "xpath=//footer[contains(@class,'footerContainer')]//button[contains(.,'__TITLE__')]   # Replace NAME with  eg. Next, Finish and Previous."
        self._variables["locTemplate_btn_footer_pOpportunityDetail"] = self.__locTemplate_btn_footer_pOpportunityDetail
        self.__loc_input_accountPrefilled_pOpportunityDetail = "xpath=//lightning-grouped-combobox[.//*[contains(text(),'Account')]]//lightning-base-combobox//input"
        self._variables["loc_input_accountPrefilled_pOpportunityDetail"] = self.__loc_input_accountPrefilled_pOpportunityDetail
        self.__loc_block_primaryCheckbox_pOpportunityDetail = "xpath=//div[contains(@class,'slds-form-element')][.//span[text()='Primary']]//lightning-input"
        self._variables["loc_block_primaryCheckbox_pOpportunityDetail"] = self.__loc_block_primaryCheckbox_pOpportunityDetail
        self.__loc_input_startDate_pOpportunityDetail = "xpath=//input[@name='Start_Date']"
        self._variables["loc_input_startDate_pOpportunityDetail"] = self.__loc_input_startDate_pOpportunityDetail
        self.__loc_input_subscriptionTerm_pOpportunityDetail = "xpath=//input[@name='Contract_Term']"
        self._variables["loc_input_subscriptionTerm_pOpportunityDetail"] = self.__loc_input_subscriptionTerm_pOpportunityDetail
        self.__loc_block_subscriptionTerm_pOpportunityDetail = "xpath=//*[@class='container slds-m-bottom_x-small']//span[contains(text(),'Contract Term')]"
        self._variables["loc_block_subscriptionTerm_pOpportunityDetail"] = self.__loc_block_subscriptionTerm_pOpportunityDetail
        self.__loc_select_contractOptOutTerm_pOpportunityDetail = "xpath=//select[@name='Contract_Opt_Out_Term']"
        self._variables["loc_select_contractOptOutTerm_pOpportunityDetail"] = self.__loc_select_contractOptOutTerm_pOpportunityDetail
        self.__loc_block_section_pOpportunityDetail = "xpath=//div[contains(@class,'region-sidebar-right')]//div[contains(@class,'container')]//span//p"
        self._variables["loc_block_section_pOpportunityDetail"] = self.__loc_block_section_pOpportunityDetail
        self.__locTemplate_text_headerField_pOpportunityDetail = "xpath=//div[@class='secondaryFields' and contains(@style,'transform')]//div[contains(.,'__FIELD__')]/p[contains(@class,'fieldComponent')]    # Replace '__FIELD__' with field name, e.g, Start Date, Expires On, Contract Terms, Net Amount and etc."
        self._variables["locTemplate_text_headerField_pOpportunityDetail"] = self.__locTemplate_text_headerField_pOpportunityDetail
        self.__loc_block_workflow_pOpportunityDetail = "xpath=//h3[contains(.,'Opportunity WorkFlow')]"
        self._variables["loc_block_workflow_pOpportunityDetail"] = self.__loc_block_workflow_pOpportunityDetail
        self.__locTemplate_text_fieldInRightSection_pOpportunityDetail = "xpath=//article[.//span[@title='__SECTION__']]//div[@class='slds-tile__detail']//dt[contains(.,'__FIELD__')]/following-sibling::dd[1]  # Replace __SECTION__ with section name in the right side, __FIELD__ with field name."
        self._variables["locTemplate_text_fieldInRightSection_pOpportunityDetail"] = self.__locTemplate_text_fieldInRightSection_pOpportunityDetail

    def confirm_specific_footer_button_on_opportunity_detail_page(self, txt_title= None):
        '''Confirm Specific Footer Button On Opportunity Detail Page - MIGRATED\nVerify action button beside title is displayed or not on opportunity detail page.\n*Argument(s):*\n- ${txt_title} - Title of the specific button to click, eg. Next, Finish and Previous.'''
        self._log_keyword_start("Confirm Specific Footer Button On Opportunity Detail Page")
        self.set_var("txt_title", txt_title)
        self._log_step("${btn_footer_pOpportunityDetail}    Replace String    ${locTemplate_btn_footer_pOpportunityDetail}    __TITLE__    ${txt_title}")
        _result = self.run_step("Replace String", "${locTemplate_btn_footer_pOpportunityDetail}", "__TITLE__", "${txt_title}")
        self.set_var("btn_footer_pOpportunityDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_footer_pOpportunityDetail}    ${WAIT}   The '${txt_title}' button is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${btn_footer_pOpportunityDetail}", "${WAIT}", "The '${txt_title}' button is not displayed on opportunity detail page.")
        return None

    def click_specific_footer_button_on_opportunity_detail_page(self, txt_title= None):
        '''Click Specific Footer Button On Opportunity Detail Page - MIGRATED\nClicks action button beside title on opportunity detail page.\n*Argument:*\n- ${txt_title} - Title of the specific button to click, eg. Next, Finish and Previous.'''
        self._log_keyword_start("Click Specific Footer Button On Opportunity Detail Page")
        self.set_var("txt_title", txt_title)
        self._log_step("${btn_footer_pOpportunityDetail}    Replace String    ${locTemplate_btn_footer_pOpportunityDetail}    __TITLE__    ${txt_title}")
        _result = self.run_step("Replace String", "${locTemplate_btn_footer_pOpportunityDetail}", "__TITLE__", "${txt_title}")
        self.set_var("btn_footer_pOpportunityDetail", _result)
        self._log_step("Wait Until Keyword Succeeds    6m    2s    Wait Until Element Is Visible    ${btn_footer_pOpportunityDetail}    ${WAIT}   The '${txt_title}' button is not displayed on opportunity detail page.")
        self.run_step("Wait Until Keyword Succeeds", "6m", "2s", "Wait Until Element Is Visible", "${btn_footer_pOpportunityDetail}", "${WAIT}", "The '${txt_title}' button is not displayed on opportunity detail page.")
        self._log_step("Click Element Using Javascript   ${btn_footer_pOpportunityDetail}")
        self.run_step("Click Element Using Javascript", "${btn_footer_pOpportunityDetail}")
        return None

    def get_account_name_prefilled_on_opportunity_detail_page(self):
        '''Get Account Name Prefilled On Opportunity Detail Page - MIGRATED\nReturns the value prefilled in the Account field on opportunity detail page.\n*Returns:*\n- ${txt_accountName} - Text of the account name prefilled.'''
        self._log_keyword_start("Get Account Name Prefilled On Opportunity Detail Page")
        self._log_step("Wait Until Keyword Succeeds    6m    2s    Wait Until Page Contains Element   ${loc_input_accountPrefilled_pOpportunityDetail}    ${WAIT}    The Account section is not prefilled as expected on opportunity detail page.")
        self.run_step("Wait Until Keyword Succeeds", "6m", "2s", "Wait Until Page Contains Element", "${loc_input_accountPrefilled_pOpportunityDetail}", "${WAIT}", "The Account section is not prefilled as expected on opportunity detail page.")
        self._log_step("${txt_accountName}    Get Element Attribute    ${loc_input_accountPrefilled_pOpportunityDetail}    placeholder")
        _result = self.run_step("Get Element Attribute", "${loc_input_accountPrefilled_pOpportunityDetail}", "placeholder")
        self.set_var("txt_accountName", _result)
        self._log_step("Return From Keyword    ${txt_accountName}")
        self.run_step("Return From Keyword", "${txt_accountName}")
        return None

    def confirm_opportunity_workflow_section_is_displayed_on_opportunity_detail_page(self):
        '''Confirm Opportunity Workflow Section Is Displayed On Opportunity Detail Page - MIGRATED\nVerify whether the Opportunity Workflow is displayed on opportunity detail page.'''
        self._log_keyword_start("Confirm Opportunity Workflow Section Is Displayed On Opportunity Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_workflow_pOpportunityDetail}   ${WAIT}   The Opportunity Workflow is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_workflow_pOpportunityDetail}", "${WAIT}", "The Opportunity Workflow is not displayed on opportunity detail page.")
        return None

    def confirm_primary_checkbox_enabled_on_opportunity_detail_page(self):
        '''Confirm Primary Checkbox Enabled On Opportunity Detail Page - MIGRATED\nVerify whether the Primary checkbox is enabled on opportunity detail page.'''
        self._log_keyword_start("Confirm Primary Checkbox Enabled On Opportunity Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_primaryCheckbox_pOpportunityDetail}   ${WAIT}   The Primary checkbox is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_primaryCheckbox_pOpportunityDetail}", "${WAIT}", "The Primary checkbox is not displayed on opportunity detail page.")
        self._log_step("${isChecked}    Get Element Attribute    ${loc_block_primaryCheckbox_pOpportunityDetail}    checked")
        _result = self.run_step("Get Element Attribute", "${loc_block_primaryCheckbox_pOpportunityDetail}", "checked")
        self.set_var("isChecked", _result)
        self._log_step("Should Not Be Empty    ${isChecked}    The Primary checkbox is not selected on opportunity detail page.")
        self.run_step("Should Not Be Empty", "${isChecked}", "The Primary checkbox is not selected on opportunity detail page.")
        return None

    def confirm_start_date_field_displayed_on_opportunity_detail_page(self):
        '''Confirm Start Date Field Displayed On Opportunity Detail Page - MIGRATED\nVerify whether the Start Date field is displayed on opportunity detail page.'''
        self._log_keyword_start("Confirm Start Date Field Displayed On Opportunity Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_input_startDate_pOpportunityDetail}   ${WAIT}   The Start Date field is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_startDate_pOpportunityDetail}", "${WAIT}", "The Start Date field is not displayed on opportunity detail page.")
        return None

    def confirm_contract_term_field_displayed_on_opportunity_detail_page(self):
        '''Confirm Contract Term Field Displayed On Opportunity Detail Page - MIGRATED\nVerify whether the Contract Term field is displayed on opportunity detail page.'''
        self._log_keyword_start("Confirm Contract Term Field Displayed On Opportunity Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_subscriptionTerm_pOpportunityDetail}   ${WAIT}   The Contract Term field is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_subscriptionTerm_pOpportunityDetail}", "${WAIT}", "The Contract Term field is not displayed on opportunity detail page.")
        return None

    def input_text_into_contract_term_field_on_opportunity_detail_page(self, text= None):
        '''Input Text Into Contract Term Field On Opportunity Detail Page - MIGRATED\nInput Text into Contract Term Field on opportunity detail page.\n*Argument:*\n- ${text} - Text of terms to input.'''
        self._log_keyword_start("Input Text Into Contract Term Field On Opportunity Detail Page")
        self.set_var("text", text)
        self._log_step("Wait Until Element Is Visible    ${loc_input_subscriptionTerm_pOpportunityDetail}    ${WAIT}   The 'Contract Term field is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_subscriptionTerm_pOpportunityDetail}", "${WAIT}", "The 'Contract Term field is not displayed on opportunity detail page.")
        self._log_step("Input Text    ${loc_input_subscriptionTerm_pOpportunityDetail}    ${text}")
        self.run_step("Input Text", "${loc_input_subscriptionTerm_pOpportunityDetail}", "${text}")
        self._log_step("Press Keys    ${loc_input_subscriptionTerm_pOpportunityDetail}    RETURN")
        self.run_step("Press Keys", "${loc_input_subscriptionTerm_pOpportunityDetail}", "RETURN")
        return None

    def input_date_into_start_date_section_on_opportunity_detail_page(self, date= None):
        '''Input Date Into Start Date Section On Opportunity Detail Page - MIGRATED\nInput date into Start Date section on opportunity detail page.\n*Argument:*\n- ${date} - Text of date to input.'''
        self._log_keyword_start("Input Date Into Start Date Section On Opportunity Detail Page")
        self.set_var("date", date)
        self._log_step("Wait Until Element Is Visible    ${loc_input_startDate_pOpportunityDetail}    ${WAIT}   The 'Start Date' input section is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_input_startDate_pOpportunityDetail}", "${WAIT}", "The 'Start Date' input section is not displayed on opportunity detail page.")
        self._log_step("Click Element Using Javascript    ${loc_input_startDate_pOpportunityDetail}")
        self.run_step("Click Element Using Javascript", "${loc_input_startDate_pOpportunityDetail}")
        self._log_step("Clear Element Text    ${loc_input_startDate_pOpportunityDetail}")
        self.run_step("Clear Element Text", "${loc_input_startDate_pOpportunityDetail}")
        self._log_step("Input Text    ${loc_input_startDate_pOpportunityDetail}    ${date}")
        self.run_step("Input Text", "${loc_input_startDate_pOpportunityDetail}", "${date}")
        self._log_step("Press Keys    ${loc_input_startDate_pOpportunityDetail}   RETURN")
        self.run_step("Press Keys", "${loc_input_startDate_pOpportunityDetail}", "RETURN")
        return None

    def select_contract_opt_out_term_dropdown_option_on_opportunity_detail_page(self, term= None):
        '''Select Contract Opt Out Term Dropdown Option On Opportunity Detail Page - MIGRATED\nSelects the given term in the Contract Opt Out Term Dropdown Option.\nArguments:\n- ${term} - Text of term to select.'''
        self._log_keyword_start("Select Contract Opt Out Term Dropdown Option On Opportunity Detail Page")
        self.set_var("term", term)
        self._log_step("Wait Until Element Is Visible    ${loc_select_contractOptOutTerm_pOpportunityDetail}    ${WAIT}    The Contract Opt Out Term dropdown is not displayed on opportunity detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_select_contractOptOutTerm_pOpportunityDetail}", "${WAIT}", "The Contract Opt Out Term dropdown is not displayed on opportunity detail page.")
        self._log_step("Select From List By Label    ${loc_select_contractOptOutTerm_pOpportunityDetail}    ${term}")
        self.run_step("Select From List By Label", "${loc_select_contractOptOutTerm_pOpportunityDetail}", "${term}")
        return None

    def get_section_text_displayed_on_opportunity_detail_page(self):
        '''Get Section Text Displayed On Opportunity Detail Page - MIGRATED\nReturns the text displayed in section on opportunity detail page.\n*Returns:*\n- ${txt_message} - Text of specific message displayed in section.'''
        self._log_keyword_start("Get Section Text Displayed On Opportunity Detail Page")
        self._log_step("Wait Until Keyword Succeeds    2min    2s    Page Should Contain Element    ${loc_block_section_pOpportunityDetail}    The section is not displayed on opportunity detail page.")
        self.run_step("Wait Until Keyword Succeeds", "2min", "2s", "Page Should Contain Element", "${loc_block_section_pOpportunityDetail}", "The section is not displayed on opportunity detail page.")
        self._log_step("${txt_message}    Get Element Attribute    ${loc_block_section_pOpportunityDetail}    textContent")
        _result = self.run_step("Get Element Attribute", "${loc_block_section_pOpportunityDetail}", "textContent")
        self.set_var("txt_message", _result)
        self._log_step("Return From Keyword    ${txt_message}")
        self.run_step("Return From Keyword", "${txt_message}")
        return None

    def get_header_field_value_by_name_on_opportunity_detail_page(self, txt_name= None):
        '''Get Header Field Value By Name On Opportunity Detail Page - MIGRATED\nGet the text of specific field in header on details page.\n*Argument:*\n- ${txt_name} - Text of header field name.\n*Returns:*\n- ${txt_value} - The text of header field value.'''
        self._log_keyword_start("Get Header Field Value By Name On Opportunity Detail Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${text_headerField_pOpportunityDetail}    Replace String    ${locTemplate_text_headerField_pOpportunityDetail}    __FIELD__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_text_headerField_pOpportunityDetail}", "__FIELD__", "${txt_name}")
        self.set_var("text_headerField_pOpportunityDetail", _result)
        self._log_step("Wait Until Element Is Visible     ${text_headerField_pOpportunityDetail}    ${WAIT}    The value of '${txt_name}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${text_headerField_pOpportunityDetail}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self._log_step("${txt_value}    Get Text    ${text_headerField_pOpportunityDetail}")
        _result = self.run_step("Get Text", "${text_headerField_pOpportunityDetail}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def get_field_value_in_right_specific_section_on_opportunity_detail_page(self, txt_sectionname= None, txt_field= None):
        '''Get Field Value In Right Specific Section On Opportunity Detail Page - MIGRATED\nReturns the field value in specific section on Opportunity Detail page.\n*Argument(s):*\n- ${txt_sectionName} - Text of right section name.\n- ${txt_field} - Name of field.\n*Returns:*\n- ${txt_value} - The text of field value.'''
        self._log_keyword_start("Get Field Value In Right Specific Section On Opportunity Detail Page")
        self.set_var("txt_sectionname", txt_sectionname)
        self.set_var("txt_field", txt_field)
        self._log_step("${loc_text_fieldInRightSection}    Set Variable    ${locTemplate_text_fieldInRightSection_pOpportunityDetail.replace('__SECTION__','${txt_sectionName}').replace('__FIELD__','${txt_field}')}")
        _result = self.run_step("Set Variable", "${locTemplate_text_fieldInRightSection_pOpportunityDetail.replace('__SECTION__','${txt_sectionName}').replace('__FIELD__','${txt_field}')}")
        self.set_var("loc_text_fieldInRightSection", _result)
        self._log_step("Scroll To Element    ${loc_text_fieldInRightSection}")
        self.run_step("Scroll To Element", "${loc_text_fieldInRightSection}")
        self._log_step("Wait Until Element Is Visible     ${loc_text_fieldInRightSection}    ${WAIT}    The value of '${txt_field}' in section '${txt_sectionName}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_fieldInRightSection}", "${WAIT}", "The value of '${txt_field}' in section '${txt_sectionName}' is not visible.")
        self._log_step("${txt_value}    Get Text    ${loc_text_fieldInRightSection}")
        _result = self.run_step("Get Text", "${loc_text_fieldInRightSection}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def confirm_dcusign_status_is_completed_on_detail_page(self):
        '''Confirm DcuSign Status Is Completed On Detail Page - MIGRATED\nVerify whether the dousign status is completed on details page.'''
        self._log_keyword_start("Confirm DcuSign Status Is Completed On Detail Page")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("${envelopeStatus}    Get Field Value In Right Specific Section On Opportunity Detail Page    DocuSign Status    Envelope Status")
        _result = self.run_step("Get Field Value In Right Specific Section On Opportunity Detail Page", "DocuSign Status", "Envelope Status")
        self.set_var("envelopeStatus", _result)
        self._log_step("Run Keyword And Continue On Failure    Should Be Equal    ${envelopeStatus}    Completed    The Envelope Status of Docusign should be Completed, but not.")
        self.run_step("Run Keyword And Continue On Failure", "Should Be Equal", "${envelopeStatus}", "Completed", "The Envelope Status of Docusign should be Completed, but not.")
        return None
