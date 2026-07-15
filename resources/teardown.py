from library.robot_resource_base import RobotResourceBase


class Teardown(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        # No variables defined in source resource.
        pass

    def fail_screen_and_close_all_browers(self):
        '''Fail Screen And Close All Browers - MIGRATED\nCapture screensot and close all browsers.'''
        self._log_keyword_start("Fail Screen And Close All Browers")
        self._log_step("${random}    Generate Random String    5")
        _result = self.run_step("Generate Random String", "5")
        self.set_var("random", _result)
        self._log_step("${browserIsOpen} =    Is A Browser Open")
        _result = self.run_step("Is A Browser Open")
        self.set_var("browserIsOpen", _result)
        self._log_step("Run Keyword If    ${browserIsOpen}    Log Location")
        self.run_step("Run Keyword If", "${browserIsOpen}", "Log Location")
        self._log_step("Capture Page Screenshot      fail_${random}.png")
        self.run_step("Capture Page Screenshot", "fail_${random}.png")
        self._log_step("Run Keyword And Ignore Error    Close All Browsers")
        self.run_step("Run Keyword And Ignore Error", "Close All Browsers")
        return None
