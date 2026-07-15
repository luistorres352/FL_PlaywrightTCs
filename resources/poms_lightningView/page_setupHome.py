from library.robot_resource_base import RobotResourceBase


class PageSetupHome(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_block_setupTree_pSetupHome = "xpath=//ul[.//*[.='Setup Home']]"
        self._variables["loc_block_setupTree_pSetupHome"] = self.__loc_block_setupTree_pSetupHome
        self.__locTemplate_link_setupTreeItem_pSetupHome = "xpath=(//nav//a[contains(normalize-space(.),'__NAME__')] | //a[@title='__NAME__'] | //a[contains(@aria-label,'__NAME__')] | //*[@role='treeitem']//span[normalize-space(.)='__NAME__']/ancestor::a[1])    # Replace __NAME__ with setup item."
        self._variables["locTemplate_link_setupTreeItem_pSetupHome"] = self.__locTemplate_link_setupTreeItem_pSetupHome
        self.__locTemplate_link_setupSubItem_pSetupHome = "xpath=(//ul[@role='group']//a[contains(normalize-space(.),'__NAME__')] | //ul[@role='group']//div[@title='__NAME__']//a | //nav//a[contains(@aria-label,'__NAME__')] | //a[@title='__NAME__'])"
        self._variables["locTemplate_link_setupSubItem_pSetupHome"] = self.__locTemplate_link_setupSubItem_pSetupHome

    def verfiy_setup_home_page_loaded(self):
        '''Verfiy Setup Home Page Loaded - MIGRATED\nVerify whether the setup home page loaded or not.'''
        self._log_keyword_start("Verfiy Setup Home Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    120s    2s   Element Should Be Visible    ${loc_block_setupTree_pSetupHome}    The setup nav bar on home page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Element Should Be Visible", "${loc_block_setupTree_pSetupHome}", "The setup nav bar on home page is not visible.")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Location Should Contain    /lightning/setup/    The page was not setup page in lightning view.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Location Should Contain", "/lightning/setup/", "The page was not setup page in lightning view.")
        return None

    def click_setup_item_at_the_left_by_name_on_setup_home_page(self, txt_name= None):
        '''Click Setup Item At The Left By Name On Setup Home Page - MIGRATED\nClick specific steup item at the left of page on Setup Home page.\n*Argument:*\n- ${txt_name} - Text of setup item link like Users/Data/Email/Data Classification and so on.'''
        self._log_keyword_start("Click Setup Item At The Left By Name On Setup Home Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_setupTreeItem_pSetupHome}    Replace String    ${locTemplate_link_setupTreeItem_pSetupHome}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_setupTreeItem_pSetupHome}", "__NAME__", "${txt_name}")
        self.set_var("link_setupTreeItem_pSetupHome", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${link_setupTreeItem_pSetupHome}    ${WAIT}    The setup tree item '${txt_name}' on setup home page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${link_setupTreeItem_pSetupHome}", "${WAIT}", "The setup tree item '${txt_name}' on setup home page is not visible.")
        self._log_step("Click Element    ${link_setupTreeItem_pSetupHome}")
        self.run_step("Click Element", "${link_setupTreeItem_pSetupHome}")
        return None

    def click_setup_sub_item_at_the_left_by_name_on_setup_home_page(self, txt_name= None):
        '''Click Setup Sub Item At The Left By Name On Setup Home Page - MIGRATED\nClick specific steup sub item at the left of page on Setup Home page.\n*Argument:*\n- ${txt_name} - Text of setup item link like Data Integration Rules/Permission Set Groups/Public Groups and so on.'''
        self._log_keyword_start("Click Setup Sub Item At The Left By Name On Setup Home Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_setupSubItem_pSetupHome}    Replace String    ${locTemplate_link_setupSubItem_pSetupHome}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_setupSubItem_pSetupHome}", "__NAME__", "${txt_name}")
        self.set_var("link_setupSubItem_pSetupHome", _result)
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${link_setupSubItem_pSetupHome}    ${WAIT}    The setup tree sub item '${txt_name}' on setup home page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${link_setupSubItem_pSetupHome}", "${WAIT}", "The setup tree sub item '${txt_name}' on setup home page is not visible.")
        self._log_step("Click Element    ${link_setupSubItem_pSetupHome}")
        self.run_step("Click Element", "${link_setupSubItem_pSetupHome}")
        return None
