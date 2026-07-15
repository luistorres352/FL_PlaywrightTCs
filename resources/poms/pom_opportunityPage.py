from library.robot_resource_base import RobotResourceBase


class PomOpportunityPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_opportunitiesPageHeader = "xpath=//h2[contains(.,'Opportunity')]"
        self._variables["loc_opportunitiesPageHeader"] = self.__loc_opportunitiesPageHeader
        self.__loc_createNewButton = "id=createNewLabel"
        self._variables["loc_createNewButton"] = self.__loc_createNewButton
        self.__loc_createNewMenu = "id=createNewMenu"
        self._variables["loc_createNewMenu"] = self.__loc_createNewMenu
        self.__loc_NewOpportunityLink = "xpath=//div[@id='createNewMenu']//a[contains(.,'Opportunity')]"
        self._variables["loc_NewOpportunityLink"] = self.__loc_NewOpportunityLink
        self.__loc_pinLeftSideButton = "id=pinIndicator"
        self._variables["loc_pinLeftSideButton"] = self.__loc_pinLeftSideButton

    def verify_opportunity_page_loaded(self):
        '''Verify Opportunity Page Loaded - MIGRATED\nVerifies the Opportunity Page loaded.'''
        self._log_keyword_start("Verify Opportunity Page Loaded")
        self._log_step("sleep    4")
        self.run_step("sleep", "4")
        self._log_step("Wait Until Element Is Visible    ${loc_opportunitiesPageHeader}")
        self.run_step("Wait Until Element Is Visible", "${loc_opportunitiesPageHeader}")
        return None

    def click_new_opportunity(self):
        '''Click New Opportunity - MIGRATED\nClick "Create New" then click "Opportunity"'''
        self._log_keyword_start("Click New Opportunity")
        self._log_step("${status} =    Run Keyword And Return Status    Element Should Be Visible    ${loc_createNewButton}")
        _result = self.run_step("Run Keyword And Return Status", "Element Should Be Visible", "${loc_createNewButton}")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}    Click Element    ${loc_pinLeftSideButton}")
        self.run_step("Run Keyword If", "not ${status}", "Click Element", "${loc_pinLeftSideButton}")
        self._log_step("Wait Until Element Is Visible    ${loc_pinLeftSideButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_pinLeftSideButton}")
        self._log_step("Click Element    ${loc_createNewButton}")
        self.run_step("Click Element", "${loc_createNewButton}")
        self._log_step("Wait Until Element Is VIsible    ${loc_createNewMenu}")
        self.run_step("Wait Until Element Is VIsible", "${loc_createNewMenu}")
        self._log_step("Wait Until Element Is Visible    ${loc_NewOpportunityLink}")
        self.run_step("Wait Until Element Is Visible", "${loc_NewOpportunityLink}")
        self._log_step("Click Element    ${loc_NewOpportunityLink}")
        self.run_step("Click Element", "${loc_NewOpportunityLink}")
        return None
