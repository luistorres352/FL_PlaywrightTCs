from library.robot_resource_base import RobotResourceBase


class PageProductSelection(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_iframe_frame_pProductSelection = "xpath=//div[@class='oneAlohaPage']//iframe"
        self._variables["loc_iframe_frame_pProductSelection"] = self.__loc_iframe_frame_pProductSelection
        self.__loc_text_header_pProductSelection = "css=sb-page-header h1 sb-i18n"
        self._variables["loc_text_header_pProductSelection"] = self.__loc_text_header_pProductSelection
        self.__locTemplate_checkbox_product_pProductSelection = "css=sb-table-row[name='__BUNDLE__'] div#selectionContainer   # Replace '__BUNDLE__' colomns name in the specific row"
        self._variables["locTemplate_checkbox_product_pProductSelection"] = self.__locTemplate_checkbox_product_pProductSelection
        self.__locTemplate_checkboxIndex_product_pProductSelection = "css=sb-table-row[index='__INDEX__'] div#selectionContainer   # Replace '__INDEX__' colomns index in the specific row"
        self._variables["locTemplate_checkboxIndex_product_pProductSelection"] = self.__locTemplate_checkboxIndex_product_pProductSelection
        self.__locTemplate_btn_headerBtn_pProductSelection = "css=paper-button#pl__BUTTON__   # Replace '__BUTTON__' with button header button, e.g, Select, SelectMore, Cancel."
        self._variables["locTemplate_btn_headerBtn_pProductSelection"] = self.__locTemplate_btn_headerBtn_pProductSelection
        self.__loc_input_searchBar_pProductSelection = "css=sb-search-bar#headersearch input#itemLabel"
        self._variables["loc_input_searchBar_pProductSelection"] = self.__loc_input_searchBar_pProductSelection
        self.__loc_btn_searchBtn_pProductSelection = "css=sb-search-bar#headersearch paper-button#search"
        self._variables["loc_btn_searchBtn_pProductSelection"] = self.__loc_btn_searchBtn_pProductSelection
        self.__loc_text_quoteStatus_pOpportunityDetail = "xpath=//body[contains(@class,'cWebMDQuoteSyncStatus')]//p[@style]"
        self._variables["loc_text_quoteStatus_pOpportunityDetail"] = self.__loc_text_quoteStatus_pOpportunityDetail

    def select_iframe_on_product_selection_page(self):
        '''Select Iframe On Product Selection Page - MIGRATED\nSelect iframe on Product Selection page page.'''
        self._log_keyword_start("Select Iframe On Product Selection Page")
        self._log_step("Wait Until Element Is Visible     ${loc_iframe_frame_pProductSelection}    ${WAIT}   The iframe is not displayed on product selection page.")
        self.run_step("Wait Until Element Is Visible", "${loc_iframe_frame_pProductSelection}", "${WAIT}", "The iframe is not displayed on product selection page.")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    2s    Select Frame    ${loc_iframe_frame_pProductSelection}")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "2s", "Select Frame", "${loc_iframe_frame_pProductSelection}")
        return None

    def verify_product_selection_page_loaded(self):
        '''Verify Product Selection Page loaded - MIGRATED\nChecks if the Product Selection loaded.'''
        self._log_keyword_start("Verify Product Selection Page loaded")
        self._log_step("Select Iframe On Product Selection Page")
        self.run_step("Select Iframe On Product Selection Page")
        self._log_step("Wait Shadow Element Is Visible    ${loc_text_header_pProductSelection}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_header_pProductSelection}", "${WAIT}")
        self._log_step("${text}    Get Shadow Text    ${loc_text_header_pProductSelection}")
        _result = self.run_step("Get Shadow Text", "${loc_text_header_pProductSelection}")
        self.set_var("text", _result)
        self._log_step("Should Be Equal    ${text}    Product Selection    The Product Selection page is not loaded.")
        self.run_step("Should Be Equal", "${text}", "Product Selection", "The Product Selection page is not loaded.")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def input_text_into_search_box_on_product_selection_page(self, text= None):
        '''Input Text Into Search Box On Product Selection Page - MIGRATED\nInput text into search box on Product Selection page.\n*Arguments:*\n-${text}- Search text.'''
        self._log_keyword_start("Input Text Into Search Box On Product Selection Page")
        self.set_var("text", text)
        self._log_step("Select Iframe On Product Selection Page")
        self.run_step("Select Iframe On Product Selection Page")
        self._log_step("Wait Shadow Element Is Visible     ${loc_input_searchBar_pProductSelection}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_input_searchBar_pProductSelection}", "${WAIT}")
        self._log_step("Clear Shadow Element     ${loc_input_searchBar_pProductSelection}")
        self.run_step("Clear Shadow Element", "${loc_input_searchBar_pProductSelection}")
        self._log_step("Input Shadow Element    ${loc_input_searchBar_pProductSelection}    ${text}")
        self.run_step("Input Shadow Element", "${loc_input_searchBar_pProductSelection}", "${text}")
        self._log_step("Sleep   2s   #wait for page refreshed")
        self.run_step("Sleep", "2s", "#wait for page refreshed")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_search_button_on_product_selection_page(self):
        '''Click Search Button On Product Selection Page - MIGRATED\nClick Search button on Product Selection page.'''
        self._log_keyword_start("Click Search Button On Product Selection Page")
        self._log_step("Select Iframe On Product Selection Page")
        self.run_step("Select Iframe On Product Selection Page")
        self._log_step("Wait Shadow Element Is Visible     ${loc_btn_searchBtn_pProductSelection}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_btn_searchBtn_pProductSelection}", "${WAIT}")
        self._log_step("Sleep    5s    #wait the page loaded")
        self.run_step("Sleep", "5s", "#wait the page loaded")
        self._log_step("Click Shadow Element    ${loc_btn_searchBtn_pProductSelection}")
        self.run_step("Click Shadow Element", "${loc_btn_searchBtn_pProductSelection}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_designated_checkbox_on_product_selection_page(self, column1= None, column2= None):
        '''Click Designated Checkbox On Product Selection Page - MIGRATED\nClicks the designated checkbox on Product Selection page.\n*Arguments:*\n-${column1}- The 1st column text.\n-${column2}- The 2nd column text.'''
        self._log_keyword_start("Click Designated Checkbox On Product Selection Page")
        self.set_var("column1", column1)
        self.set_var("column2", column2)
        self._log_step("${checkbox_product_pProductSelection}    Replace String    ${locTemplate_checkbox_product_pProductSelection}    __BUNDLE__    ${column2}")
        _result = self.run_step("Replace String", "${locTemplate_checkbox_product_pProductSelection}", "__BUNDLE__", "${column2}")
        self.set_var("checkbox_product_pProductSelection", _result)
        self._log_step("Select Iframe On Product Selection Page")
        self.run_step("Select Iframe On Product Selection Page")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Wait Shadow Element Is Visible    ${checkbox_product_pProductSelection}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Wait Shadow Element Is Visible", "${checkbox_product_pProductSelection}")
        self._log_step("Scroll To Shadow Element    ${checkbox_product_pProductSelection}")
        self.run_step("Scroll To Shadow Element", "${checkbox_product_pProductSelection}")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Click Shadow Element    ${checkbox_product_pProductSelection}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Click Shadow Element", "${checkbox_product_pProductSelection}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_designated_checkbox_by_index_on_product_selection_page(self, index= None):
        '''Click Designated Checkbox By Index On Product Selection Page - MIGRATED\nClicks the designated checkbox by index on Product Selection page.\n*Arguments:*\n-${index}- The column index.'''
        self._log_keyword_start("Click Designated Checkbox By Index On Product Selection Page")
        self.set_var("index", index)
        self._log_step("${checkboxIndex_product_pProductSelection}    Replace String    ${locTemplate_checkboxIndex_product_pProductSelection}    __INDEX__    ${index}")
        _result = self.run_step("Replace String", "${locTemplate_checkboxIndex_product_pProductSelection}", "__INDEX__", "${index}")
        self.set_var("checkboxIndex_product_pProductSelection", _result)
        self._log_step("Select Iframe On Product Selection Page")
        self.run_step("Select Iframe On Product Selection Page")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Wait Shadow Element Is Visible    ${checkboxIndex_product_pProductSelection}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Wait Shadow Element Is Visible", "${checkboxIndex_product_pProductSelection}")
        self._log_step("Scroll To Shadow Element    ${checkboxIndex_product_pProductSelection}")
        self.run_step("Scroll To Shadow Element", "${checkboxIndex_product_pProductSelection}")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Click Shadow Element    ${checkboxIndex_product_pProductSelection}")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Click Shadow Element", "${checkboxIndex_product_pProductSelection}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def click_designated_header_button_on_product_selection_page(self, btnname= None):
        '''Click Designated Header Button On Product Selection Page - MIGRATED\nClicks the specific header button on Product Selection page.\n*Arguments:*\n- ${btnName} - Button name. e.g, Select, Select & Add More, Cancel.'''
        self._log_keyword_start("Click Designated Header Button On Product Selection Page")
        self.set_var("btnname", btnname)
        self._log_step("Select Iframe On Product Selection Page")
        self.run_step("Select Iframe On Product Selection Page")
        self._log_step("${loc_btn_headerBtn_pProductSelection}    Replace String    ${locTemplate_btn_headerBtn_pProductSelection}     __BUTTON__    ${btnName}")
        _result = self.run_step("Replace String", "${locTemplate_btn_headerBtn_pProductSelection}", "__BUTTON__", "${btnName}")
        self.set_var("loc_btn_headerBtn_pProductSelection", _result)
        self._log_step("Wait Shadow Element Is Visible     ${loc_btn_headerBtn_pProductSelection}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_btn_headerBtn_pProductSelection}", "${WAIT}")
        self._log_step("Click Shadow Element    ${loc_btn_headerBtn_pProductSelection}")
        self.run_step("Click Shadow Element", "${loc_btn_headerBtn_pProductSelection}")
        self._log_step("[Teardown]   Unselect Frame")
        self.run_step("[Teardown]", "Unselect Frame")
        return None

    def get_text_of_status_for_quote_on_product_selection_page(self):
        '''Get Text Of Status For Quote On Product Selection Page - MIGRATED\nGet the status text for quote On Product Selection Page.\n*Returns:*\n- ${text_status} - Text of quote status.'''
        self._log_keyword_start("Get Text Of Status For Quote On Product Selection Page")
        self._log_step("Wait Until Keyword Succeeds    1m    2s    Wait Until Element Is Visible    ${loc_text_quoteStatus_pOpportunityDetail}     ${WAIT}    The status is not visible in Make a Payment component.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "2s", "Wait Until Element Is Visible", "${loc_text_quoteStatus_pOpportunityDetail}", "${WAIT}", "The status is not visible in Make a Payment component.")
        self._log_step("${text_status}    Get Text    ${loc_text_quoteStatus_pOpportunityDetail}")
        _result = self.run_step("Get Text", "${loc_text_quoteStatus_pOpportunityDetail}")
        self.set_var("text_status", _result)
        self._log_step("Return From Keyword    ${text_status}")
        self.run_step("Return From Keyword", "${text_status}")
        return None
