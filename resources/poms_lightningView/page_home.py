from library.robot_resource_base import RobotResourceBase


class PageHome(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        # No variables defined in source resource.
        pass

    def verify_home_page_in_lightning_view_loaded(self):
        '''Verify Home Page In Lightning View Loaded - MIGRATED\nVerify home page loaded in lightning view.'''
        self._log_keyword_start("Verify Home Page In Lightning View Loaded")
        self._log_step("Wait Until Keyword Succeeds    2m    1    Location Should Contain    lightning")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Location Should Contain", "lightning")
        self._log_step("Confirm Specific Tab Is Selected In Header    Home")
        self.run_step("Confirm Specific Tab Is Selected In Header", "Home")
        return None
