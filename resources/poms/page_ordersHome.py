from library.robot_resource_base import RobotResourceBase


class PageOrdersHome(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_h3_tableHeader_pOrdersHome = "xpath=//td[@class='pbTitle']//*[text()='Recent Orders']"
        self._variables["loc_h3_tableHeader_pOrdersHome"] = self.__loc_h3_tableHeader_pOrdersHome
        self.__locTemplate_recentOrder_pOrdersHome = "xpath=//th[contains(@scope,'row')]//a[contains(text(),'_NAME_')]    # Replace _NAME_ with the name of the company wanted"
        self._variables["locTemplate_recentOrder_pOrdersHome"] = self.__locTemplate_recentOrder_pOrdersHome

    def verify_orders_home_page_loaded(self):
        '''Verify Orders Home Page Loaded - MIGRATED\nVerifies if the Orders Home page loaded'''
        self._log_keyword_start("Verify Orders Home Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_h3_tableHeader_pOrdersHome}    ${WAIT}    Orders Home page did not load (${loc_h3_tableHeader_pOrdersHome})")
        self.run_step("Wait Until Element Is Visible", "${loc_h3_tableHeader_pOrdersHome}", "${WAIT}", "Orders Home page did not load (${loc_h3_tableHeader_pOrdersHome})")
        self._log_step("Run Keyword If    '${BROWSER}' == 'firefox'    Sleep    3s    # Time for page to load")
        self.run_step("Run Keyword If", "'${BROWSER}' == 'firefox'", "Sleep", "3s", "# Time for page to load")
        return None

    def click_recent_order_by_name_on_orders_home_page(self, name= None):
        '''Click Recent Order By Name On Orders Home Page - MIGRATED\nClicks a order in the recent orders table by the name given\n*Arguments*\n| ${name} | Name of the company |'''
        self._log_keyword_start("Click Recent Order By Name On Orders Home Page")
        self.set_var("name", name)
        self._log_step("${loc}    Replace String    ${locTemplate_recentOrder_pOrdersHome}    _NAME_    ${name}")
        _result = self.run_step("Replace String", "${locTemplate_recentOrder_pOrdersHome}", "_NAME_", "${name}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Element Is Visible    ${loc}    ${WAIT}    Recent Order did not load (${loc})")
        self.run_step("Wait Until Element Is Visible", "${loc}", "${WAIT}", "Recent Order did not load (${loc})")
        self._log_step("Click Element    ${loc}")
        self.run_step("Click Element", "${loc}")
        return None
