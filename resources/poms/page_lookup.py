from library.robot_resource_base import RobotResourceBase


class PageLookup(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_frame_search_pLookup = "xpath=//frame[@title='Search']"
        self._variables["loc_frame_search_pLookup"] = self.__loc_frame_search_pLookup
        self.__loc_textBox_search_pLookup = "css=input#lksrch"
        self._variables["loc_textBox_search_pLookup"] = self.__loc_textBox_search_pLookup
        self.__loc_btn_go_pLookup = "xpath=//input[@name='go']"
        self._variables["loc_btn_go_pLookup"] = self.__loc_btn_go_pLookup
        self.__loc_frame_results_pLookup = "xpath=//frame[@title='Results']"
        self._variables["loc_frame_results_pLookup"] = self.__loc_frame_results_pLookup
        self.__loc_link_searchResult_pLookup = "xpath=//th[@scope='row']/a"
        self._variables["loc_link_searchResult_pLookup"] = self.__loc_link_searchResult_pLookup

    def verify_lookup_page_loaded(self):
        '''Verify Lookup Page Loaded - MIGRATED\nVerifies that Lookup page is loaded.'''
        self._log_keyword_start("Verify Lookup Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_frame_search_pLookup}    30s    Lookup page can't be loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_frame_search_pLookup}", "30s", "Lookup page can't be loaded.")
        return None

    def select_search_frame_on_lookup_page(self):
        '''Select Search Frame On Lookup Page - MIGRATED\nSelects the search frame on Lookup page.'''
        self._log_keyword_start("Select Search Frame On Lookup Page")
        self._log_step("Wait Until Element Is Visible    ${loc_frame_search_pLookup}    ${WAIT}    The search frame is not visible on Lookup page.")
        self.run_step("Wait Until Element Is Visible", "${loc_frame_search_pLookup}", "${WAIT}", "The search frame is not visible on Lookup page.")
        self._log_step("Select Frame    ${loc_frame_search_pLookup}")
        self.run_step("Select Frame", "${loc_frame_search_pLookup}")
        return None

    def input_keyword_on_lookup_page(self, txt_keyword= None):
        '''Input Keyword On Lookup Page - MIGRATED\nInputs keyword to search on Lookup page.\n*Argument(s):*\n- ${txt_keyword} - The keyword you'll enter to search the desired item'''
        self._log_keyword_start("Input Keyword On Lookup Page")
        self.set_var("txt_keyword", txt_keyword)
        self._log_step("Select Search Frame On Lookup Page")
        self.run_step("Select Search Frame On Lookup Page")
        self._log_step("Wait Until Element Is Visible    ${loc_textBox_search_pLookup}    ${WAIT}    The search text box is not visible on Lookup page.")
        self.run_step("Wait Until Element Is Visible", "${loc_textBox_search_pLookup}", "${WAIT}", "The search text box is not visible on Lookup page.")
        self._log_step("Input Text    ${loc_textBox_search_pLookup}    ${txt_keyword}")
        self.run_step("Input Text", "${loc_textBox_search_pLookup}", "${txt_keyword}")
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        return None

    def click_go_button_on_lookup_page(self):
        '''Click Go Button On Lookup Page - MIGRATED\nClicks 'Go!' button on Lookup page.'''
        self._log_keyword_start("Click Go Button On Lookup Page")
        self._log_step("Select Search Frame On Lookup Page")
        self.run_step("Select Search Frame On Lookup Page")
        self._log_step("Wait Until Element Is Visible    ${loc_btn_go_pLookup}    ${WAIT}    'Go!' button is not visible on Lookup page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_go_pLookup}", "${WAIT}", "'Go!' button is not visible on Lookup page.")
        self._log_step("Click Element    ${loc_btn_go_pLookup}")
        self.run_step("Click Element", "${loc_btn_go_pLookup}")
        self._log_step("Unselect Frame")
        self.run_step("Unselect Frame")
        return None

    def click_search_result_link_on_lookup_page(self):
        '''Click Search Result Link On Lookup Page - MIGRATED\nClicks the link of the search result on Lookup page.'''
        self._log_keyword_start("Click Search Result Link On Lookup Page")
        self._log_step("Wait Until Element Is Visible    ${loc_frame_results_pLookup}    ${WAIT}    The results frame is not visble on Lookup page.")
        self.run_step("Wait Until Element Is Visible", "${loc_frame_results_pLookup}", "${WAIT}", "The results frame is not visble on Lookup page.")
        self._log_step("Select Frame    ${loc_frame_results_pLookup}")
        self.run_step("Select Frame", "${loc_frame_results_pLookup}")
        self._log_step("Wait Until Element Is Visible    ${loc_link_searchResult_pLookup}    ${WAIT}    Link of the search result is not visible on Lookup page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_searchResult_pLookup}", "${WAIT}", "Link of the search result is not visible on Lookup page.")
        self._log_step("Click Element    ${loc_link_searchResult_pLookup}    # After clicking, the popup window will be closed. So no need to unselect the frame")
        self.run_step("Click Element", "${loc_link_searchResult_pLookup}", "# After clicking, the popup window will be closed. So no need to unselect the frame")
        return None
