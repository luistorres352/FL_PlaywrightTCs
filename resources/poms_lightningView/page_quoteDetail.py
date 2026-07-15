from library.robot_resource_base import RobotResourceBase


class PageQuoteDetail(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_btn_specifcBtn_pQuoteDetail = "xpath=//div[@class='inlineFooter' or contains(@class,'modal-footer')]//button[.='__NAME__']    # Replace __NAME__ with button name on popup, eg. Cancel, Submit."
        self._variables["locTemplate_btn_specifcBtn_pQuoteDetail"] = self.__locTemplate_btn_specifcBtn_pQuoteDetail
        self.__loc_block_modal_pQuoteDetail = "xpath=//div[contains(@class,'modal-header') or contains(@class,'modal-container')]//div[contains(@class,'modal-header')]//*[contains(.,'Submit for Approval') or contains(.,'Confirmation')]"
        self._variables["loc_block_modal_pQuoteDetail"] = self.__loc_block_modal_pQuoteDetail

    def verify_confirmation_modal_loaded(self):
        '''Verify Confirmation Modal Loaded - MIGRATED\nVerify whether the Confirmation modal loaded or not.'''
        self._log_keyword_start("Verify Confirmation Modal Loaded")
        self._log_step("Wait Until Keyword Succeeds    2m    1    Page Should Contain Element     ${loc_block_modal_pQuoteDetail}    The Confirmation modal is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1", "Page Should Contain Element", "${loc_block_modal_pQuoteDetail}", "The Confirmation modal is not visible.")
        return None

    def click_button_by_name_on_confirmation_popup_on_quote_detail_page(self, txt_name= None):
        '''Click Button By Name On Confirmation Popup On Quote Detail Page - MIGRATED\nClick button by name in Confirmation modal on Quote Detail Page.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Button By Name On Confirmation Popup On Quote Detail Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_specifcBtn_pQuoteDetail}    Replace String    ${locTemplate_btn_specifcBtn_pQuoteDetail}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_pQuoteDetail}", "__NAME__", "${txt_name}")
        self.set_var("btn_specifcBtn_pQuoteDetail", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    1    Page Should Contain Element     ${btn_specifcBtn_pQuoteDetail}    The '${txt_name}' button is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1", "Page Should Contain Element", "${btn_specifcBtn_pQuoteDetail}", "The '${txt_name}' button is not visible.")
        self._log_step("Click Element Using Javascript    ${btn_specifcBtn_pQuoteDetail}")
        self.run_step("Click Element Using Javascript", "${btn_specifcBtn_pQuoteDetail}")
        return None
