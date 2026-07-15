from library.robot_resource_base import RobotResourceBase


class PomLoginVerificationPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        # No variables defined in source resource.
        pass

    def verify_login_verification_page_loaded(self):
        '''Verify Login Verification Page Loaded - MIGRATED\nVerifies that the Login Verification Page loaded.'''
        self._log_keyword_start("Verify Login Verification Page Loaded")
        self._log_step("Comment    ${pageLoaded} =    run keyword and return status    wait until keyword succeeds    ${WAIT}    1s    element should be visible")
        self.run_step("Comment", "${pageLoaded} =", "run keyword and return status", "wait until keyword succeeds", "${WAIT}", "1s", "element should be visible")
        self._log_step("Comment    return from keyword    ${verificationPageLoaded}")
        self.run_step("Comment", "return from keyword", "${verificationPageLoaded}")
        return None
