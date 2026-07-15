from library.robot_resource_base import RobotResourceBase


class PageQuoteLines(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pQuoteLines = "xpath=//div[contains(@class,'page-header')]//h1[contains(.,'Quote Lines')]"
        self._variables["loc_text_header_pQuoteLines"] = self.__loc_text_header_pQuoteLines

    def verify_quote_lines_page_loaded(self):
        '''Verify Quote Lines Page Loaded - MIGRATED\nChecks if the Quote Lines page loaded.'''
        self._log_keyword_start("Verify Quote Lines Page Loaded")
        self._log_step("Wait Until Element Is Visible     ${loc_text_header_pQuoteLines}    ${WAIT}   The Quote Lines page is not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pQuoteLines}", "${WAIT}", "The Quote Lines page is not loaded.")
        return None
