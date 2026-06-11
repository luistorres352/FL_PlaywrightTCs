from library.robot_resource_base import RobotResourceBase


class PomBasePage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
    ]
    DEPENDENT_LIBRARIES = [
        "SeleniumLibrary",
        "String",
        "Collections",
        "DateTime",
        "../../python_library/ExtendedSeleniumLibrary.py",
        "../../python_library/find_email.py",
        "../../python_library/generateDict.py",
        "../../python_library/storedAccounts.py",
        "../../python_library/calculations.py",
        "../../python_library/shadowDom.py",
        "JSONLibrary",
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self._variables["BROWSER"] = "chrome"
        self._variables["REMOTE"] = "${EMPTY}"
        self._variables["WAIT"] = "15s"
        self._variables["ENVIRONMENT"] = "uat"
        self._variables["SMB_USERNAME"] = "qa@prod.health.uat"
        self._variables["SMB_PASSWORD"] = "test4321!"
        self._variables["DF_USERNAME"] = "DFBA_Automation@ibpxl.com"
        self._variables["DF_PASSWORD"] = "DFBA-1206"
        self._variables["STAG_USERNAME"] = "sfdc-boss@bond2.ib.regression"
        self._variables["STAG_PASSWORD"] = "IBbond2020d"
        self._variables["UAT_USERNAME"] = "bondqa@prod.health.uat"
        self._variables["UAT_PASSWORD"] = "IBbond2025i!"
        self._variables["FULLCOPY_USERNAME"] = "bondqa@prod.health.fullcopy"
        self._variables["FULLCOPY_PASSWORD"] = "IBbond2020j"
        self._variables["REGRESSION_USERNAME"] = "bondqa@prod.health.regression"
        self._variables["REGRESSION_PASSWORD"] = "IBbond2025FG!"
        self._variables["QA2_USERNAME"] = "bondqa@ib.com.qa2"
        self._variables["QA2_PASSWORD"] = "Daredevil@05"
        self._variables["QA_USERNAME"] = "bondqa@findlaw.ib.uat"
        self._variables["QA_PASSWORD"] = "Iblaw@326"

    def generate_base_page_url(self, vertical= None):
        '''Generate Base Page URL - MIGRATED\nGenerates a base page url where automation will start.'''
        self._log_keyword_start("Generate Base Page URL")
        self.set_var("vertical", vertical)
        self._log_step("${productionURL}    Set Variable If    \"${vertical.lower()}\" == \"df\"    https://demandforce.my.salesforce.com/    https://na10.salesforce.com/")
        _result = self.run_step("Set Variable If", "\"${vertical.lower()}\" == \"df\"", "https://demandforce.my.salesforce.com/", "https://na10.salesforce.com/")
        self.set_var("productionURL", _result)
        self._log_step("${loginURL} =    Set Variable If    '${ENVIRONMENT.lower()}' == 'staging' or '${ENVIRONMENT.lower()}' == 'uat' or '${ENVIRONMENT.lower()}' == 'fullcopy' or '${ENVIRONMENT.lower()}' == 'regression' or '${ENVIRONMENT.lower()}' == 'qa2' or '${ENVIRONMENT.lower()}' == 'qa'      https://test.salesforce.com/    ${productionURL}    # Else use production url")
        _result = self.run_step("Set Variable If", "'${ENVIRONMENT.lower()}' == 'staging' or '${ENVIRONMENT.lower()}' == 'uat' or '${ENVIRONMENT.lower()}' == 'fullcopy' or '${ENVIRONMENT.lower()}' == 'regression' or '${ENVIRONMENT.lower()}' == 'qa2' or '${ENVIRONMENT.lower()}' == 'qa'", "https://test.salesforce.com/", "${productionURL}", "# Else use production url")
        self.set_var("loginURL", _result)
        self._log_step("Set Test Variable    ${loginURL}")
        self.run_step("Set Test Variable", "${loginURL}")
        self._log_step("Return from Keyword    ${loginURL}")
        self.run_step("Return from Keyword", "${loginURL}")
        return None
