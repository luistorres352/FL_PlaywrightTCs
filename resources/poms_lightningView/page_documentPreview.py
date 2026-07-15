from library.robot_resource_base import RobotResourceBase


class PageDocumentPreview(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_frame_pDocumentPreview = "xpath=//iframe[contains(@title,'accessibility title') and @scrolling='yes']"
        self._variables["loc_iframe_frame_pDocumentPreview"] = self.__loc_iframe_frame_pDocumentPreview
        self.__loc_block_documentView_pDocumentPreview = "xpath=//embed[@type='application/pdf']"
        self._variables["loc_block_documentView_pDocumentPreview"] = self.__loc_block_documentView_pDocumentPreview

    def verify_document_preview_page_loaded(self):
        '''Verify Document Preview Page Loaded - MIGRATED\nVerified document preview page has loaded.'''
        self._log_keyword_start("Verify Document Preview Page Loaded")
        self._log_step("Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible     ${loc_iframe_frame_pDocumentPreview}    ${WAIT}    The document view iframe is not displayed.")
        self.run_step("Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${loc_iframe_frame_pDocumentPreview}", "${WAIT}", "The document view iframe is not displayed.")
        self._log_step("Select Frame    ${loc_iframe_frame_pDocumentPreview}")
        self.run_step("Select Frame", "${loc_iframe_frame_pDocumentPreview}")
        self._log_step("Wait Until Element Is Visible     ${loc_block_documentView_pDocumentPreview}    60s    The document preview is not displayed.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_documentView_pDocumentPreview}", "60s", "The document preview is not displayed.")
        self._log_step("[Teardown]    Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None
