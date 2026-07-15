from library.robot_resource_base import RobotResourceBase


class PomLeadsPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self._variables["newLeadButton"] = "xpath=//input[@name='new']"

    def verify_leads_page_loaded(self):
        '''Verify Leads Page Loaded - MIGRATED\nVerifies the Leads Page loaded.'''
        self._log_keyword_start("Verify Leads Page Loaded")
        self._log_step("wait until keyword succeeds    ${WAIT}    1s    element should be visible    ${newLeadButton}")
        self.run_step("wait until keyword succeeds", "${WAIT}", "1s", "element should be visible", "${newLeadButton}")
        return None

    def click_on_new_lead_button(self):
        '''Click On New Lead Button - MIGRATED\nClicks on 'new' button'''
        self._log_keyword_start("Click On New Lead Button")
        self._log_step("wait until element is visible    ${newLeadButton}    ${WAIT}")
        self.run_step("wait until element is visible", "${newLeadButton}", "${WAIT}")
        self._log_step("click element    ${newLeadButton}")
        self.run_step("click element", "${newLeadButton}")
        return None
