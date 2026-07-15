from library.robot_resource_base import RobotResourceBase


class ComponentQLEPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_cQLE = "css=#pageLabel"
        self._variables["loc_text_header_cQLE"] = self.__loc_text_header_cQLE
        self.__locTemplate_section_groups_cQLE = "css=sb-le-group#SECTION_ID h2#groupHeaderName"
        self._variables["locTemplate_section_groups_cQLE"] = self.__locTemplate_section_groups_cQLE
        self.__loc_row_product_cQLE = "css=div#groups div.sf-le-table-cell[field=\"SBQQ__ProductName__c\"]"
        self._variables["loc_row_product_cQLE"] = self.__loc_row_product_cQLE
        self.__loc_btn_actionBtns_cQLE = "css=paper-button.notFirst.primary.--desktop"
        self._variables["loc_btn_actionBtns_cQLE"] = self.__loc_btn_actionBtns_cQLE

    def verify_qle_page_loaded(self):
        '''Verify QLE Page Loaded - MIGRATED\nVerifies QLE Page loaded.'''
        self._log_keyword_start("Verify QLE Page Loaded")
        self._log_step("Wait Shadow Element Is Visible    ${loc_text_header_cQLE}   30")
        self.run_step("Wait Shadow Element Is Visible", "${loc_text_header_cQLE}", "30")
        return None

    def verify_sections_and_products_visible_or_reload_on_qle_page(self):
        '''Verify Sections And Products Visible Or Reload On QLE Page - MIGRATED\nVerifies that at least one product is visible under the groups section. Reloads the page if no product rows are found.'''
        self._log_keyword_start("Verify Sections And Products Visible Or Reload On QLE Page")
        self._log_step("&{sections}=    Create Dictionary    Advertisements=Group_2    Listings=Group_3    Web Services=Group_4    AdVantage=Group_5")
        _result = self.run_step("Create Dictionary", "Advertisements=Group_2", "Listings=Group_3", "Web Services=Group_4", "AdVantage=Group_5")
        self.set_var("sections", _result)
        self._log_step("FOR    ${section}    ${group_id}    IN    &{sections}")
        self.run_step("FOR", "${section}", "${group_id}", "IN", "&{sections}")
        self._log_step("${locator}=    Replace String    ${locTemplate_section_groups_cQLE}    SECTION_ID    ${group_id}")
        _result = self.run_step("Replace String", "${locTemplate_section_groups_cQLE}", "SECTION_ID", "${group_id}")
        self.set_var("locator", _result)
        self._log_step("Log To Console    Checking section: ${section} with locator: ${locator}")
        self.run_step("Log To Console", "Checking section: ${section} with locator: ${locator}")
        self._log_step("Wait Shadow Element Is Visible    ${locator}")
        self.run_step("Wait Shadow Element Is Visible", "${locator}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("${products_present}=    Get Shadow Element Count    ${loc_row_product_cQLE}")
        _result = self.run_step("Get Shadow Element Count", "${loc_row_product_cQLE}")
        self.set_var("products_present", _result)
        self._log_step("Run Keyword If    ${products_present} == 0    Reload Page")
        self.run_step("Run Keyword If", "${products_present} == 0", "Reload Page")
        return None

    def click_action_button_on_qle_page_by_name(self, button_text= None):
        '''Click Action Button On QLE Page By Name - MIGRATED\nClicks on the action button on the QLE page.\n*Argument(s):*\n- ${button_text} - Name of the button.'''
        self._log_keyword_start("Click Action Button On QLE Page By Name")
        self.set_var("button_text", button_text)
        self._log_step("Wait Shadow Element Is Visible    ${loc_btn_actionBtns_cQLE}    ${WAIT}")
        self.run_step("Wait Shadow Element Is Visible", "${loc_btn_actionBtns_cQLE}", "${WAIT}")
        self._log_step("${buttons}=    Get Shadow Elements    ${loc_btn_actionBtns_cQLE}")
        _result = self.run_step("Get Shadow Elements", "${loc_btn_actionBtns_cQLE}")
        self.set_var("buttons", _result)
        self._log_step("FOR    ${btn}    IN    @{buttons}")
        self.run_step("FOR", "${btn}", "IN", "@{buttons}")
        self._log_step("${text}=    Get Shadow Element Text    ${btn}")
        _result = self.run_step("Get Shadow Element Text", "${btn}")
        self.set_var("text", _result)
        self._log_step("Continue For Loop If    '${text}' != '${button_text}'")
        self.run_step("Continue For Loop If", "'${text}' != '${button_text}'")
        self._log_step("Wait Shadow Element Is Visible    ${btn}")
        self.run_step("Wait Shadow Element Is Visible", "${btn}")
        self._log_step("Js Click Shadow Webelement    ${btn}")
        self.run_step("Js Click Shadow Webelement", "${btn}")
        self._log_step("Exit For Loop")
        self.run_step("Exit For Loop")
        self._log_step("END")
        self.run_step("END")
        return None
