from library.robot_resource_base import RobotResourceBase


class PomCaseDetailPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_caseDetailHeader = "xpath=//*[@class='mainTitle' and text()='Case Detail']"
        self._variables["loc_caseDetailHeader"] = self.__loc_caseDetailHeader
        self.__loc_caseDescription = "xpath=//td[text()='Description']/following-sibling::td"
        self._variables["loc_caseDescription"] = self.__loc_caseDescription
        self.__loc_attachmentLink = "xpath=//div[contains(@id, 'RelatedAttachmentList')]//tr[contains(@class, 'dataRow')]/th/a"
        self._variables["loc_attachmentLink"] = self.__loc_attachmentLink
        self.__loc_tr_openActivities_pCaseDetail = "xpath=//div[contains(@id,'RelatedActivityList')]//tr[contains(@class,'dataRow')]"
        self._variables["loc_tr_openActivities_pCaseDetail"] = self.__loc_tr_openActivities_pCaseDetail
        self.__loc_text_caseDetail_pCaseDetail = "xpath=//*[@class='mainTitle' and text()='Case Detail']"
        self._variables["loc_text_caseDetail_pCaseDetail"] = self.__loc_text_caseDetail_pCaseDetail
        self.__loc_text_caseDescription_pCaseDetail = "xpath=//td[text()='Description']/following-sibling::td"
        self._variables["loc_text_caseDescription_pCaseDetail"] = self.__loc_text_caseDescription_pCaseDetail
        self.__loc_link_attachment_pCaseDetail = "xpath=//div[contains(@id, 'RelatedAttachmentList')]//tr[contains(@class, 'dataRow')]/th/a"
        self._variables["loc_link_attachment_pCaseDetail"] = self.__loc_link_attachment_pCaseDetail
        self.__loc_link_accountName_pCaseDetail = "xpath=//tr[./td[contains(text(),'Account Name')]]/td[2]/div/a"
        self._variables["loc_link_accountName_pCaseDetail"] = self.__loc_link_accountName_pCaseDetail
        self.__loc_link_description_pCaseDetail = "xpath=//tr[./td[contains(text(),'Description')]]/td[2]//a"
        self._variables["loc_link_description_pCaseDetail"] = self.__loc_link_description_pCaseDetail
        self.__locTemplate_text_detailValue_pCaseDetail = "xpath=//td[contains(text(),'__TEXT__')]/following-sibling::td"
        self._variables["locTemplate_text_detailValue_pCaseDetail"] = self.__locTemplate_text_detailValue_pCaseDetail
        self.__loc_link_pdfFile_pCaseDetail = "xpath=//a[contains(text(),'.pdf') and contains(@class,'actionlink')]"
        self._variables["loc_link_pdfFile_pCaseDetail"] = self.__loc_link_pdfFile_pCaseDetail
        self.__loc_block_caseOrigin_pCaseDetail = "xpath=//td[text()='Case Origin']/following-sibling::td/div"
        self._variables["loc_block_caseOrigin_pCaseDetail"] = self.__loc_block_caseOrigin_pCaseDetail

    def verify_case_detail_page_has_loaded(self):
        '''Verify Case Detail Page Has Loaded - MIGRATED\nVerifies the Case Detail Page has loaded and is ready to be interacted with.'''
        self._log_keyword_start("Verify Case Detail Page Has Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_caseDetail_pCaseDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_caseDetail_pCaseDetail}", "${WAIT}")
        return None

    def get_case_description_on_case_detail_page(self):
        '''Get Case Description On Case Detail Page - MIGRATED\nReturns the description for the case that is displayed. If the case was created from an email, the email text will appear here.'''
        self._log_keyword_start("Get Case Description On Case Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_text_caseDescription_pCaseDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_caseDescription_pCaseDetail}", "${WAIT}")
        self._log_step("${descriptionText}=    Get Text    ${loc_text_caseDescription_pCaseDetail}")
        _result = self.run_step("Get Text", "${loc_text_caseDescription_pCaseDetail}")
        self.set_var("descriptionText", _result)
        self._log_step("Return From Keyword    ${descriptionText}")
        self.run_step("Return From Keyword", "${descriptionText}")
        return None

    def get_attachment_name_on_case_detail_page(self):
        '''Get Attachment Name On Case Detail Page - MIGRATED\nReturns the name of the attachment file in the case.'''
        self._log_keyword_start("Get Attachment Name On Case Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_attachment_pCaseDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_attachment_pCaseDetail}", "${WAIT}")
        self._log_step("${attachmentName}=    Get Text    ${loc_link_attachment_pCaseDetail}")
        _result = self.run_step("Get Text", "${loc_link_attachment_pCaseDetail}")
        self.set_var("attachmentName", _result)
        self._log_step("Return From Keyword    ${attachmentName}")
        self.run_step("Return From Keyword", "${attachmentName}")
        return None

    def get_account_name_on_case_detail_page(self):
        '''Get Account Name On Case Detail Page - MIGRATED\nReturns string of account name on case detail page\n*Returns:*\n- ${accountName} - Account name on case detail page'''
        self._log_keyword_start("Get Account Name On Case Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_accountName_pCaseDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_accountName_pCaseDetail}", "${WAIT}")
        self._log_step("${accountName}    Get Text    ${loc_link_accountName_pCaseDetail}")
        _result = self.run_step("Get Text", "${loc_link_accountName_pCaseDetail}")
        self.set_var("accountName", _result)
        self._log_step("Return From Keyword    ${accountName}")
        self.run_step("Return From Keyword", "${accountName}")
        return None

    def get_number_of_open_activities_on_case_detail_page(self):
        '''Get Number Of Open Activities On Case Detail Page - MIGRATED\nReturns the number of cases in the Cases table'''
        self._log_keyword_start("Get Number Of Open Activities On Case Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_tr_openActivities_pCaseDetail}    ${WAIT}    Open Activities did not load (${loc_tr_openActivities_pCaseDetail})")
        self.run_step("Wait Until Element Is Visible", "${loc_tr_openActivities_pCaseDetail}", "${WAIT}", "Open Activities did not load (${loc_tr_openActivities_pCaseDetail})")
        self._log_step("${count}    Get Element Count    ${loc_tr_openActivities_pCaseDetail}")
        _result = self.run_step("Get Element Count", "${loc_tr_openActivities_pCaseDetail}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        return None

    def click_link_in_description_on_case_detail_page(self):
        '''Click Link In Description On Case Detail Page - MIGRATED\nClicks the link in description section on case detail page'''
        self._log_keyword_start("Click Link In Description On Case Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_description_pCaseDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_description_pCaseDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_description_pCaseDetail}")
        self.run_step("Click Element", "${loc_link_description_pCaseDetail}")
        return None

    def get_detail_value_on_case_detail_page(self, detail= None):
        '''Get Detail Value On Case Detail Page - MIGRATED\nReturns the value of a specific detail on case detail page\n*Argument:*\n- ${detail} - Detail to get value\n*Returns:*\n- ${value} - Value of the detail'''
        self._log_keyword_start("Get Detail Value On Case Detail Page")
        self.set_var("detail", detail)
        self._log_step("${locator}    Replace String    ${locTemplate_text_detailValue_pCaseDetail}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_detailValue_pCaseDetail}", "__TEXT__", "${detail}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("${value}    Get Text    ${locator}")
        _result = self.run_step("Get Text", "${locator}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def get_pdf_file_name_on_case_detail_page(self):
        '''Get PDF File Name On Case Detail Page - MIGRATED\nReturns PDF file name on case detail page\n*Returns:*\n- ${name} - PDF file name'''
        self._log_keyword_start("Get PDF File Name On Case Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_pdfFile_pCaseDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_pdfFile_pCaseDetail}", "${WAIT}")
        self._log_step("${name}    Get Text    ${loc_link_pdfFile_pCaseDetail}")
        _result = self.run_step("Get Text", "${loc_link_pdfFile_pCaseDetail}")
        self.set_var("name", _result)
        self._log_step("Return From Keyword    ${name}")
        self.run_step("Return From Keyword", "${name}")
        return None

    def is_case_origin_correct_on_case_detail_page(self, txt_caseorigin= None):
        '''Is Case Origin Correct On Case Detail Page - MIGRATED\nReturns a boolean indicating whether the case origin is correct on Case Detail page or not.\n*Returns:*\n- ${isCorrect} - {Boolean) True if the case origin is correct on Case Detail page. False otherwise\n*Argument(s):*\n- ${txt_caseOrigin} - The given correct case origin to check'''
        self._log_keyword_start("Is Case Origin Correct On Case Detail Page")
        self.set_var("txt_caseorigin", txt_caseorigin)
        self._log_step("Wait Until Element Is Visible    ${loc_block_caseOrigin_pCaseDetail}    ${WAIT}    The value of case origin is not visible on Case Detail page.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_caseOrigin_pCaseDetail}", "${WAIT}", "The value of case origin is not visible on Case Detail page.")
        self._log_step("${isCorrect}    Run Keyword And Return Status    Element Text Should Be    ${loc_block_caseOrigin_pCaseDetail}    ${txt_caseOrigin}    The value of case origin is not '${txt_caseOrigin}' on Case Detail page.")
        _result = self.run_step("Run Keyword And Return Status", "Element Text Should Be", "${loc_block_caseOrigin_pCaseDetail}", "${txt_caseOrigin}", "The value of case origin is not '${txt_caseOrigin}' on Case Detail page.")
        self.set_var("isCorrect", _result)
        self._log_step("Return From Keyword    ${isCorrect}")
        self.run_step("Return From Keyword", "${isCorrect}")
        return None
