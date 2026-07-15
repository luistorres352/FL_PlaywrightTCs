from library.robot_resource_base import RobotResourceBase


class PageGenerateProposal(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pGenerateProposal = "xpath=//div[contains(@class,'bPageTitle')]//h1[normalize-space()='Generate Proposal']"
        self._variables["loc_text_header_pGenerateProposal"] = self.__loc_text_header_pGenerateProposal
        self.__loc_checkbox_outputFormatPdf_pGenerateProposal = "xpath=//label[normalize-space()='PDF']/preceding-sibling::input[@type='radio']"
        self._variables["loc_checkbox_outputFormatPdf_pGenerateProposal"] = self.__loc_checkbox_outputFormatPdf_pGenerateProposal
        self.__locTemplate_checkbox_templates_pGenerateProposal = "xpath=//div[.//h3[normalize-space()='Templates']]//tr[td[2]//span[contains(normalize-space(),'__TEMPLATE_NAME__')]]//input[@type='radio']   # Replace __TEMPLATE_NAME__ with template name."
        self._variables["locTemplate_checkbox_templates_pGenerateProposal"] = self.__locTemplate_checkbox_templates_pGenerateProposal
        self.__locTemplate_btn_specifcBtn_pGenerateProposal = "xpath=//input[@class='btn' and @value='__BUTTON_TEXT__']   # Replace __BUTTON_TEXT__ with button text."
        self._variables["locTemplate_btn_specifcBtn_pGenerateProposal"] = self.__locTemplate_btn_specifcBtn_pGenerateProposal

    def verify_generate_proposal_page_loaded(self):
        '''Verify Generate Proposal Page Loaded - MIGRATED\nVerifies Generate Proposal Page has loaded.'''
        self._log_keyword_start("Verify Generate Proposal Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pGenerateProposal}    ${WAIT}    The Generate Proposal Page has not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pGenerateProposal}", "${WAIT}", "The Generate Proposal Page has not loaded.")
        return None

    def verify_pdf_output_format_is_selected(self):
        '''Verify PDF Output Format Is Selected - MIGRATED\nVerify that PDF output format radio button is selected.'''
        self._log_keyword_start("Verify PDF Output Format Is Selected")
        self._log_step("Wait Until Element Is Visible    ${loc_checkbox_outputFormatPdf_pGenerateProposal}    ${WAIT}    PDF output format radio button is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_checkbox_outputFormatPdf_pGenerateProposal}", "${WAIT}", "PDF output format radio button is not visible.")
        self._log_step("${isChecked}    Get Element Attribute    ${loc_checkbox_outputFormatPdf_pGenerateProposal}    checked")
        _result = self.run_step("Get Element Attribute", "${loc_checkbox_outputFormatPdf_pGenerateProposal}", "checked")
        self.set_var("isChecked", _result)
        self._log_step("Should Be Equal As Strings    ${isChecked}    true    PDF output format radio button is not selected.")
        self.run_step("Should Be Equal As Strings", "${isChecked}", "true", "PDF output format radio button is not selected.")
        return None

    def select_template_in_generate_proposal_page(self, template_name= None):
        '''Select Template In Generate Proposal Page - MIGRATED\nSelects a template in the Generate Proposal Page.\n*Argument(s):*\n- ${template_name} - The name of the template to select.'''
        self._log_keyword_start("Select Template In Generate Proposal Page")
        self.set_var("template_name", template_name)
        self._log_step("${locator}=    Replace String    ${locTemplate_checkbox_templates_pGenerateProposal}    __TEMPLATE_NAME__    ${template_name}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_templates_pGenerateProposal}", "__TEMPLATE_NAME__", "${template_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The template '${template_name}' is not visible on Generate Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The template '${template_name}' is not visible on Generate Proposal Page.")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_button_by_text_in_generate_proposal_page(self, button_text= None):
        '''Click Button By Text In Generate Proposal Page - MIGRATED\nClicks a button by text in the Generate Proposal Page.\n*Argument(s):*\n- ${button_text} - The text of the button to click.'''
        self._log_keyword_start("Click Button By Text In Generate Proposal Page")
        self.set_var("button_text", button_text)
        self._log_step("${locator}=    Replace String    ${locTemplate_btn_specifcBtn_pGenerateProposal}    __BUTTON_TEXT__    ${button_text}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_pGenerateProposal}", "__BUTTON_TEXT__", "${button_text}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    30s    The button '${button_text}' is not visible on Generate Proposal Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "30s", "The button '${button_text}' is not visible on Generate Proposal Page.")
        self._log_step("Scroll Element Into View    ${locator}")
        self.run_step("Scroll Element Into View", "${locator}")
        self._log_step("Click Button    ${locator}")
        self.run_step("Click Button", "${locator}")
        return None
