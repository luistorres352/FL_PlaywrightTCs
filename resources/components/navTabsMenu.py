from library.robot_resource_base import RobotResourceBase


class NavTabsMenu(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_leadsTab = "xpath=//a[@title='Leads Tab']"
        self._variables["loc_leadsTab"] = self.__loc_leadsTab
        self.__loc_opportunitiesTab = "css=li#Opportunity_Tab a"
        self._variables["loc_opportunitiesTab"] = self.__loc_opportunitiesTab
        self.__loc_casesTab = "css=li#Case_Tab a"
        self._variables["loc_casesTab"] = self.__loc_casesTab
        self.__locTemplate_a_navTab_cNavTabsMenu = "xpath=//ul[@id='tabBar']//a[text()='_NAME_']    # Replace _NAME_ with the name of the tab wanted"
        self._variables["locTemplate_a_navTab_cNavTabsMenu"] = self.__locTemplate_a_navTab_cNavTabsMenu
        self.__loc_link_lead_cNavTabsMenu = "xpath=//a[@title='Leads Tab']"
        self._variables["loc_link_lead_cNavTabsMenu"] = self.__loc_link_lead_cNavTabsMenu
        self.__loc_link_opportunities_cNavTabsMenu = "css=li#Opportunity_Tab a"
        self._variables["loc_link_opportunities_cNavTabsMenu"] = self.__loc_link_opportunities_cNavTabsMenu
        self.__loc_link_case_cNavTabsMenu = "css=li#Case_Tab a"
        self._variables["loc_link_case_cNavTabsMenu"] = self.__loc_link_case_cNavTabsMenu
        self.__loc_link_home_cNavTabsMenu = "css=li#home_Tab a"
        self._variables["loc_link_home_cNavTabsMenu"] = self.__loc_link_home_cNavTabsMenu
        self.__loc_icon_plus_cNavTabsMenu = "xpath=//li[contains(@id,'AllTab')]/a"
        self._variables["loc_icon_plus_cNavTabsMenu"] = self.__loc_icon_plus_cNavTabsMenu

    def click_leads_tab_in_nav_tabs_menu(self):
        '''Click Leads Tab In Nav Tabs Menu - MIGRATED\nClicks on the "Leads" tab in the nav tab menu'''
        self._log_keyword_start("Click Leads Tab In Nav Tabs Menu")
        self._log_step("wait until element is visible    ${loc_link_lead_cNavTabsMenu}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_link_lead_cNavTabsMenu}", "${WAIT}")
        self._log_step("click element    ${loc_link_lead_cNavTabsMenu}")
        self.run_step("click element", "${loc_link_lead_cNavTabsMenu}")
        return None

    def click_opportunities_tab_in_nav_tabs_menu(self):
        '''Click Opportunities Tab In Nav Tabs Menu - MIGRATED\nClicks on the "Opportunities" tab in the nav tab menu'''
        self._log_keyword_start("Click Opportunities Tab In Nav Tabs Menu")
        self._log_step("wait until element is visible    ${loc_link_opportunities_cNavTabsMenu}    ${WAIT}")
        self.run_step("wait until element is visible", "${loc_link_opportunities_cNavTabsMenu}", "${WAIT}")
        self._log_step("click element    ${loc_link_opportunities_cNavTabsMenu}")
        self.run_step("click element", "${loc_link_opportunities_cNavTabsMenu}")
        return None

    def click_cases_tab_in_nav_tabs_menu(self):
        '''Click Cases Tab In Nav Tabs Menu - MIGRATED\nClicks the "Cases" tab in the nav tab menu'''
        self._log_keyword_start("Click Cases Tab In Nav Tabs Menu")
        self._log_step("Wait Until Element Is Visible    ${loc_link_case_cNavTabsMenu}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_case_cNavTabsMenu}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_case_cNavTabsMenu}")
        self.run_step("Click Element", "${loc_link_case_cNavTabsMenu}")
        return None

    def click_home_tab_in_nav_tabs_menu(self):
        '''Click Home Tab In Nav Tabs Menu - MIGRATED\nClicks on the Home tab in the left of the nav bar.'''
        self._log_keyword_start("Click Home Tab In Nav Tabs Menu")
        self._log_step("Wait Until Element Is Visible    ${loc_link_home_cNavTabsMenu}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_home_cNavTabsMenu}", "${WAIT}")
        self._log_step("Click Element    ${loc_link_home_cNavTabsMenu}")
        self.run_step("Click Element", "${loc_link_home_cNavTabsMenu}")
        return None

    def click_tab_link_by_name_on_navigation_menu(self, name= None):
        '''Click Tab Link By Name On Navigation Menu - MIGRATED\nClicks the tab based on the name given\n*Arguments*\n| ${name} | Name of the tab wanted |'''
        self._log_keyword_start("Click Tab Link By Name On Navigation Menu")
        self.set_var("name", name)
        self._log_step("${loc}    Replace String    ${locTemplate_a_navTab_cNavTabsMenu}    _NAME_    ${name}")
        _result = self.run_step("Replace String", "${locTemplate_a_navTab_cNavTabsMenu}", "_NAME_", "${name}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Element Is Visible    ${loc}    ${WAIT}    Tab did not load (${loc})")
        self.run_step("Wait Until Element Is Visible", "${loc}", "${WAIT}", "Tab did not load (${loc})")
        self._log_step("Click Element    ${loc}")
        self.run_step("Click Element", "${loc}")
        return None

    def click_plus_icon_in_nav_tabs_menu(self):
        '''Click Plus Icon In Nav Tabs Menu - MIGRATED\nClicks plus icon in nav tabs menu'''
        self._log_keyword_start("Click Plus Icon In Nav Tabs Menu")
        self._log_step("Wait Until Element Is Visible    ${loc_icon_plus_cNavTabsMenu}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_icon_plus_cNavTabsMenu}", "${WAIT}")
        self._log_step("Click Element    ${loc_icon_plus_cNavTabsMenu}")
        self.run_step("Click Element", "${loc_icon_plus_cNavTabsMenu}")
        return None
