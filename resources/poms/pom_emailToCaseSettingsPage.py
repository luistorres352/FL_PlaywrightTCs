from library.robot_resource_base import RobotResourceBase


class PomEmailToCaseSettingsPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_link_supportEmail_pEmailToCaseSettings = "xpath=//a[contains(text(), 'support@imatrix.com')]/parent::td/following-sibling::td//a[contains(text(), 'support')]"
        self._variables["loc_link_supportEmail_pEmailToCaseSettings"] = self.__loc_link_supportEmail_pEmailToCaseSettings
        self.__loc_routingAddressesTableHeader = "xpath=//div[@class='pbHeader']//h3[text()='Routing Addresses']"
        self._variables["loc_routingAddressesTableHeader"] = self.__loc_routingAddressesTableHeader

    def verify_email_to_case_settings_page_loaded(self):
        '''Verify Email To Case Settings Page Loaded - MIGRATED\nVerifies the Email To Case Settings Page has loaded and is ready to be interacted with.'''
        self._log_keyword_start("Verify Email To Case Settings Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_routingAddressesTableHeader}")
        self.run_step("Wait Until Element Is Visible", "${loc_routingAddressesTableHeader}")
        return None

    def get_support_email_service_address_on_email_to_case_settings_page(self):
        '''Get Support Email Service Address On Email To Case Settings Page - MIGRATED\nReturns the Support Email Service Address from the page.'''
        self._log_keyword_start("Get Support Email Service Address On Email To Case Settings Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_supportEmail_pEmailToCaseSettings}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_link_supportEmail_pEmailToCaseSettings}", "${WAIT}")
        self._log_step("${emailAddress}=    Get Text    ${loc_link_supportEmail_pEmailToCaseSettings}")
        _result = self.run_step("Get Text", "${loc_link_supportEmail_pEmailToCaseSettings}")
        self.set_var("emailAddress", _result)
        self._log_step("Return From Keyword    ${emailAddress}")
        self.run_step("Return From Keyword", "${emailAddress}")
        return None
