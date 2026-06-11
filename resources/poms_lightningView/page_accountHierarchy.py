from library.robot_resource_base import RobotResourceBase


class PageAccountHierarchy(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pAccountHierarchy = "xpath=//h1[contains(@class,'slds-page-header__title')][contains(.,'Account Hierarchy')]"
        self._variables["loc_text_header_pAccountHierarchy"] = self.__loc_text_header_pAccountHierarchy
        self.__loc_link_accountName_pAccountHierarchy = "xpath=(//div[contains(@class,'hierarchyScroller')]//tbody//tr//th//a)"
        self._variables["loc_link_accountName_pAccountHierarchy"] = self.__loc_link_accountName_pAccountHierarchy
        self.__locTemplate_link_childName_pAccountHierarchy = "xpath=//div[contains(@class,'hierarchyScroller')]//tbody//tr[__INDEX__]//th//a"
        self._variables["locTemplate_link_childName_pAccountHierarchy"] = self.__locTemplate_link_childName_pAccountHierarchy
        self.__loc_link_parentAccount_pAccountHierarchy = "xpath=//th[contains(@class,'slds-tree__item') and .//span[.='current']]//a"
        self._variables["loc_link_parentAccount_pAccountHierarchy"] = self.__loc_link_parentAccount_pAccountHierarchy
        self.__locTemplate_link_childAccount_pAccountHierarchy = "xpath=//th[contains(@class,'slds-tree__item')]//a[text()='__NAME__']    # Replace __NAME__ with account name."
        self._variables["locTemplate_link_childAccount_pAccountHierarchy"] = self.__locTemplate_link_childAccount_pAccountHierarchy

    def verify_account_hierarchy_page_loaded(self):
        '''Verify Account Hierarchy Page Loaded - MIGRATED\nVerifies Account Hierarchy Page has loaded.'''
        self._log_keyword_start("Verify Account Hierarchy Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${loc_text_header_pAccountHierarchy}    ${WAIT}    The Account Hierarchy Page has not loaded.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_text_header_pAccountHierarchy}", "${WAIT}", "The Account Hierarchy Page has not loaded.")
        return None

    def get_count_of_all_accounts_on_account_hierarchy_page(self):
        '''Get Count Of All Accounts On Account Hierarchy Page - MIGRATED\nReturns the number of all accounts on the Account Hierarchy page.\n*Returns:*\n- ${number} - the number of all accounts on the Account Hierarchy page.'''
        self._log_keyword_start("Get Count Of All Accounts On Account Hierarchy Page")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${loc_link_accountName_pAccountHierarchy}    ${WAIT}    The accounts on the Account Hierarchy page are not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_link_accountName_pAccountHierarchy}", "${WAIT}", "The accounts on the Account Hierarchy page are not visible.")
        self._log_step("${number}    Get Element Count    ${loc_link_accountName_pAccountHierarchy}")
        _result = self.run_step("Get Element Count", "${loc_link_accountName_pAccountHierarchy}")
        self.set_var("number", _result)
        self._log_step("Return From Keyword    ${number}")
        self.run_step("Return From Keyword", "${number}")
        return None

    def click_name_link_by_index_on_account_hierarchy_page(self, index= None, parentaccount= None):
        '''Click Name Link By Index On Account Hierarchy Page - MIGRATED\nClick name link by index on the Account Hierarchy page.\n*Argument:*\n- ${index} - Num of row.\nVerifies the given parent account name is displayed with the text 'Current' shown next to it.\n*Arguments:*\n- ${parentAccount} - The parent account name.'''
        self._log_keyword_start("Click Name Link By Index On Account Hierarchy Page")
        self.set_var("index", index)
        self.set_var("parentaccount", parentaccount)
        self._log_step("${index}    Convert To String    ${index}")
        _result = self.run_step("Convert To String", "${index}")
        self.set_var("index", _result)
        self._log_step("${loc_link_childName_pAccountHierarchy}    Replace String    ${locTemplate_link_childName_pAccountHierarchy}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_link_childName_pAccountHierarchy}", "__INDEX__", "${index}")
        self.set_var("loc_link_childName_pAccountHierarchy", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_link_childName_pAccountHierarchy}    ${WAIT}    The name link on row '${index}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_childName_pAccountHierarchy}", "${WAIT}", "The name link on row '${index}' is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_link_childName_pAccountHierarchy}")
        self.run_step("Click Element Using Javascript", "${loc_link_childName_pAccountHierarchy}")
        self._log_step("Confirm Parent Account With Text Current Displayed On Account Hierarchy Page")
        self.run_step("Confirm Parent Account With Text Current Displayed On Account Hierarchy Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_parentAccount_pAccountHierarchy}    ${WAIT}    The Parent Account link is not visible on Account Hierarchy page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_parentAccount_pAccountHierarchy}", "${WAIT}", "The Parent Account link is not visible on Account Hierarchy page.")
        self._log_step("${account}    Get Text    ${loc_link_parentAccount_pAccountHierarchy}")
        _result = self.run_step("Get Text", "${loc_link_parentAccount_pAccountHierarchy}")
        self.set_var("account", _result)
        self._log_step("Should Contain    ${account}    ${parentAccount}    Parent Account name is not displayed with the text 'Current' shown next to it.")
        self.run_step("Should Contain", "${account}", "${parentAccount}", "Parent Account name is not displayed with the text 'Current' shown next to it.")
        return None

    def confirm_child_account_by_name_is_displayed_on_account_hierarchy_page(self, childaccount= None):
        '''Confirm Child Account By Name Is Displayed On Account Hierarchy Page - MIGRATED\nVerifies the given child account is displayed on Account Hierarchy page.\n*Arguments:*\n- ${childAccount} - The child account name.'''
        self._log_keyword_start("Confirm Child Account By Name Is Displayed On Account Hierarchy Page")
        self.set_var("childaccount", childaccount)
        self._log_step("${loc_link_childAccount_pAccountHierarchy}    Replace String    ${locTemplate_link_childAccount_pAccountHierarchy}    __NAME__    ${childAccount}")
        _result = self.run_step("Replace String", "${locTemplate_link_childAccount_pAccountHierarchy}", "__NAME__", "${childAccount}")
        self.set_var("loc_link_childAccount_pAccountHierarchy", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_link_childAccount_pAccountHierarchy}    ${WAIT}    The child Account '${childAccount}' is not visible on Account Hierarchy page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_childAccount_pAccountHierarchy}", "${WAIT}", "The child Account '${childAccount}' is not visible on Account Hierarchy page.")
        return None

    def click_child_account_by_name_on_account_hierarchy_page(self, childaccount= None):
        '''Click Child Account By Name On Account Hierarchy Page - MIGRATED\nClicks on the given child account displayed on Account Hierarchy page.\n*Arguments:*\n- ${childAccount} - The child account name.'''
        self._log_keyword_start("Click Child Account By Name On Account Hierarchy Page")
        self.set_var("childaccount", childaccount)
        self._log_step("${loc_link_childAccount_pAccountHierarchy}    Replace String    ${locTemplate_link_childAccount_pAccountHierarchy}    __NAME__    ${childAccount}")
        _result = self.run_step("Replace String", "${locTemplate_link_childAccount_pAccountHierarchy}", "__NAME__", "${childAccount}")
        self.set_var("loc_link_childAccount_pAccountHierarchy", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_link_childAccount_pAccountHierarchy}    ${WAIT}    The child Account '${childAccount}' is not visible on Account Hierarchy page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_childAccount_pAccountHierarchy}", "${WAIT}", "The child Account '${childAccount}' is not visible on Account Hierarchy page.")
        self._log_step("Click Element    ${loc_link_childAccount_pAccountHierarchy}")
        self.run_step("Click Element", "${loc_link_childAccount_pAccountHierarchy}")
        return None
