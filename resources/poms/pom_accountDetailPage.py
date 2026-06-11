from library.robot_resource_base import RobotResourceBase


class PomAccountDetailPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_accountDetailHeader = "xpath=//div[contains(@class,\"entityNameTitle\")][contains(.,\"Account\")]"
        self._variables["loc_accountDetailHeader"] = self.__loc_accountDetailHeader
        self.__loc_accountDetailOpportunityLink = "//div[contains(@id, 'Opportunity')]//a[text()='NAME']    # Replace NAME with a matching Opportunity Name String"
        self._variables["loc_accountDetailOpportunityLink"] = self.__loc_accountDetailOpportunityLink
        self.__locTemplate_btn_topButton_pAccountDetail = "xpath=//td[@id='topButtonRow']//input[contains(@value,'__TEXT__')]"
        self._variables["locTemplate_btn_topButton_pAccountDetail"] = self.__locTemplate_btn_topButton_pAccountDetail
        self.__locTemplate_link_contactAction_pAccountDetail = "xpath=//div[.//h3[contains(text(),'Contacts')] and contains(@class,'bPageBlock ')]//a[contains(text(),'__TEXT__')]"
        self._variables["locTemplate_link_contactAction_pAccountDetail"] = self.__locTemplate_link_contactAction_pAccountDetail
        self.__locTemplate_link_actionBySection_pAccountDetail = "xpath=//div[.//h3[contains(text(),'__SECTION__')] and contains(@class,'bPageBlock ')]//a[contains(text(),'__ACTION__')]"
        self._variables["locTemplate_link_actionBySection_pAccountDetail"] = self.__locTemplate_link_actionBySection_pAccountDetail
        self.__loc_link_opportunityName_pAccountDetail = "xpath=//div[./div[contains(@class,'pbHeader')]][.//h3[contains(text(),'Opportunities')]]//div[contains(@class,'pbBody')]//th/a"
        self._variables["loc_link_opportunityName_pAccountDetail"] = self.__loc_link_opportunityName_pAccountDetail
        self.__locTemplate_text_valueByTitle_pAccountDetail = "xpath=//td[contains(text(),'__TEXT__')]/following-sibling::td"
        self._variables["locTemplate_text_valueByTitle_pAccountDetail"] = self.__locTemplate_text_valueByTitle_pAccountDetail
        self.__loc_link_caseName_pAccountDetail = "xpath=//form[./div[contains(@class,'pbHeader')]][.//h3[contains(text(),'Cases')]]//div[contains(@class,'pbBody')]//td[contains(@class,'dataCell')]/a"
        self._variables["loc_link_caseName_pAccountDetail"] = self.__loc_link_caseName_pAccountDetail
        self.__loc_button_actionByText_pSearchResults = "xpath=//div[contains(@class,\"actionsContainer\")]//button[.=\"__TEXT__\"]"
        self._variables["loc_button_actionByText_pSearchResults"] = self.__loc_button_actionByText_pSearchResults
        self.__loc_button_openActionOverflow_pSearchResults = "xpath=//div[contains(@class,\"slds-page-header_record-home\")]//lightning-button-menu[contains(@class,\"slds-dropdown-trigger\")]/button"
        self._variables["loc_button_openActionOverflow_pSearchResults"] = self.__loc_button_openActionOverflow_pSearchResults
        self.__loc_a_actionByText_pSearchResults = "xpath=//div[contains(@class,\"slds-page-header_record-home\")]//a[./span[contains(@class,\"slds-truncate\")]][.=\"__TEXT__\"]"
        self._variables["loc_a_actionByText_pSearchResults"] = self.__loc_a_actionByText_pSearchResults

    def verify_account_detail_page_loaded(self):
        '''Verify Account Detail Page Loaded - MIGRATED\nVerifies Account Detail Page loaded'''
        self._log_keyword_start("Verify Account Detail Page Loaded")
        self._log_step("wait until keyword succeeds    120s    2s    element should be visible    ${loc_accountDetailHeader}")
        self.run_step("wait until keyword succeeds", "120s", "2s", "element should be visible", "${loc_accountDetailHeader}")
        return None

    def click_account_detail_opportunity_name_link(self, name= None):
        '''Click Account Detail Opportunity Name Link - MIGRATED\nClicks the link of the matching given opportunity name.\n*Argument(s):* ${name} - String of the matching opportunity name'''
        self._log_keyword_start("Click Account Detail Opportunity Name Link")
        self.set_var("name", name)
        self._log_step("${locator}=    Replace String    ${loc_accountDetailOpportunityLink}    NAME    ${name}")
        _result = self.run_step("Replace String", "${loc_accountDetailOpportunityLink}", "NAME", "${name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}")
        self.run_step("Wait Until Element Is Visible", "${locator}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_top_button_on_account_detail_page(self, text= None):
        '''Click Top Button On Account Detail Page - MIGRATED\nClicks the top button on account detail page by text\n*Argument:*\n- ${text} - Text of button to click'''
        self._log_keyword_start("Click Top Button On Account Detail Page")
        self.set_var("text", text)
        self._log_step("${btn_topButton_pAccountDetail}    Replace String    ${locTemplate_btn_topButton_pAccountDetail}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_btn_topButton_pAccountDetail}", "__TEXT__", "${text}")
        self.set_var("btn_topButton_pAccountDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${btn_topButton_pAccountDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${btn_topButton_pAccountDetail}", "${WAIT}")
        self._log_step("Click Element    ${btn_topButton_pAccountDetail}")
        self.run_step("Click Element", "${btn_topButton_pAccountDetail}")
        return None

    def click_contact_action_link_on_account_detail_page(self, text= None):
        '''Click Contact Action Link On Account Detail Page - MIGRATED\nClicks contact action link on account detail page\n*Argument:*\n- ${text} - Text to enter'''
        self._log_keyword_start("Click Contact Action Link On Account Detail Page")
        self.set_var("text", text)
        self._log_step("${actionLinkLocator}    Replace String    ${locTemplate_link_contactAction_pAccountDetail}    __TEXT__    ${text}")
        _result = self.run_step("Replace String", "${locTemplate_link_contactAction_pAccountDetail}", "__TEXT__", "${text}")
        self.set_var("actionLinkLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${actionLinkLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${actionLinkLocator}", "${WAIT}")
        self._log_step("Click Element    ${actionLinkLocator}")
        self.run_step("Click Element", "${actionLinkLocator}")
        return None

    def click_action_link_for_section_on_account_detail_page(self, section= None, action= None):
        '''Click Action Link For Section On Account Detail Page - MIGRATED\nClicks action link for section according to given text on accont detail page\n*Argument:*\n- ${section} - Text of section\n- ${action} - Text of action to click'''
        self._log_keyword_start("Click Action Link For Section On Account Detail Page")
        self.set_var("section", section)
        self.set_var("action", action)
        self._log_step("${actionLinkLocator}    Replace String    ${locTemplate_link_actionBySection_pAccountDetail}    __SECTION__    ${section}")
        _result = self.run_step("Replace String", "${locTemplate_link_actionBySection_pAccountDetail}", "__SECTION__", "${section}")
        self.set_var("actionLinkLocator", _result)
        self._log_step("${actionLinkLocator}    Replace String    ${actionLinkLocator}    __ACTION__    ${action}")
        _result = self.run_step("Replace String", "${actionLinkLocator}", "__ACTION__", "${action}")
        self.set_var("actionLinkLocator", _result)
        self._log_step("Wait Until Element Is Visible    ${actionLinkLocator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${actionLinkLocator}", "${WAIT}")
        self._log_step("Click Element    ${actionLinkLocator}")
        self.run_step("Click Element", "${actionLinkLocator}")
        return None

    def click_opportunity_link_on_account_detail_page(self):
        '''Click Opportunity Link On Account Detail Page - MIGRATED\nClick opportunity name link on account detail page'''
        self._log_keyword_start("Click Opportunity Link On Account Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_opportunityName_pAccountDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_opportunityName_pAccountDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_opportunityName_pAccountDetail}")
        self.run_step("Click Element", "${loc_link_opportunityName_pAccountDetail}")
        return None

    def get_detail_value_on_account_detail_page(self, detail= None):
        '''Get Detail Value On Account Detail Page - MIGRATED\nReturns text of the detail on account detail page\n*Argument:*\n- ${detail} - Title of detail to get\n*Returns:*\n- ${value} - Value of the detail'''
        self._log_keyword_start("Get Detail Value On Account Detail Page")
        self.set_var("detail", detail)
        self._log_step("${text_valueByTitle_pAccountDetail}    Replace String    ${locTemplate_text_valueByTitle_pAccountDetail}    __TEXT__    ${detail}")
        _result = self.run_step("Replace String", "${locTemplate_text_valueByTitle_pAccountDetail}", "__TEXT__", "${detail}")
        self.set_var("text_valueByTitle_pAccountDetail", _result)
        self._log_step("Wait Until Element Is Visible    ${text_valueByTitle_pAccountDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${text_valueByTitle_pAccountDetail}", "${WAIT}")
        self._log_step("${value}    Get Text    ${text_valueByTitle_pAccountDetail}")
        _result = self.run_step("Get Text", "${text_valueByTitle_pAccountDetail}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def click_case_link_on_account_detail_page(self):
        '''Click Case Link On Account Detail Page - MIGRATED\nClicks case link on account detail page'''
        self._log_keyword_start("Click Case Link On Account Detail Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_caseName_pAccountDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_caseName_pAccountDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_caseName_pAccountDetail}")
        self.run_step("Click Element", "${loc_link_caseName_pAccountDetail}")
        return None

    def click_action_button_on_search_results_page(self, actionbutton= None):
        '''Click Action Button On Search Results Page - MIGRATED\nClicks the action button based on the credentials given'''
        self._log_keyword_start("Click Action Button On Search Results Page")
        self.set_var("actionbutton", actionbutton)
        self._log_step("${locator}    Replace String    ${loc_button_actionByText_pSearchResults}    __TEXT__    ${actionButton}")
        _result = self.run_step("Replace String", "${loc_button_actionByText_pSearchResults}", "__TEXT__", "${actionButton}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None

    def click_action_overflow_button_on_search_results_page(self):
        '''Click Action Overflow Button On Search Results Page - MIGRATED\nClicks the overflow dropdown button'''
        self._log_keyword_start("Click Action Overflow Button On Search Results Page")
        self._log_step("Wait Until Element Is Visible    ${loc_button_openActionOverflow_pSearchResults}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_button_openActionOverflow_pSearchResults}", "${WAIT}")
        self._log_step("Click Element    ${loc_button_openActionOverflow_pSearchResults}")
        self.run_step("Click Element", "${loc_button_openActionOverflow_pSearchResults}")
        return None

    def click_action_link_on_search_results_page(self, actionbutton= None):
        '''Click Action Link On Search Results Page - MIGRATED\nClicks the action link based on the credentials given'''
        self._log_keyword_start("Click Action Link On Search Results Page")
        self.set_var("actionbutton", actionbutton)
        self._log_step("${locator}    Replace String    ${loc_a_actionByText_pSearchResults}    __TEXT__    ${actionButton}")
        _result = self.run_step("Replace String", "${loc_a_actionByText_pSearchResults}", "__TEXT__", "${actionButton}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}")
        self._log_step("Click Element    ${locator}")
        self.run_step("Click Element", "${locator}")
        return None
