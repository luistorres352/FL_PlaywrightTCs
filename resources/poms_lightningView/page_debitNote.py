from library.robot_resource_base import RobotResourceBase


class PageDebitNote(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_txt_taxResults_pContractDetails = "xpath=//*[contains(@id,'taxResults')]//*[contains(.,'__TEXT__')]    # Replace __TEXT__ with specific tax result."
        self._variables["locTemplate_txt_taxResults_pContractDetails"] = self.__locTemplate_txt_taxResults_pContractDetails

    def confirm_tax_results_is_displayed_on_debit_note_page(self, txt_result= None):
        '''Confirm Tax Results Is Displayed On Debit Note Page - MIGRATED\nVerify if the tax results displayed or not on the debit note page.\n*Arguments:*\n- ${txt_result} - The text of tax result.'''
        self._log_keyword_start("Confirm Tax Results Is Displayed On Debit Note Page")
        self.set_var("txt_result", txt_result)
        self._log_step("${loc_txt_taxResults}    Replace String    ${locTemplate_txt_taxResults_pContractDetails}    __TEXT__    ${txt_result}")
        _result = self.run_step("Replace String", "${locTemplate_txt_taxResults_pContractDetails}", "__TEXT__", "${txt_result}")
        self.set_var("loc_txt_taxResults", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${loc_txt_taxResults}    ${WAIT}    The tax result text is not displayed on the debit note page.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_txt_taxResults}", "${WAIT}", "The tax result text is not displayed on the debit note page.")
        return None
