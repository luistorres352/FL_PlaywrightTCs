from library.robot_resource_base import RobotResourceBase


class ComponentDetails(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self._variables["HEADER_URL_DIC"] = "Pre-Auth Transaction=Pre_Auth_Transaction__c    Json_history=Json__c"
        self.__locTemplate_block_pageContent_cDetails = "xpath=//div[contains(@class,'oneContent active') and (.//records-entity-label[contains(text(),'__NAME__')] or .//div[contains(text(),'__NAME__')])]      # Replace __NAME__ with page name."
        self._variables["locTemplate_block_pageContent_cDetails"] = self.__locTemplate_block_pageContent_cDetails
        self.__locTemplate_txt_deatilsField_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[self::span or self::label][contains(normalize-space(.),'__NAME__')]/ancestor::div[contains(@class,'slds-form-element') or contains(@class,'output')][1]//*[@data-output-element-id='output-field'] | //div[contains(@class,'oneContent active')]//*[self::span or self::label][contains(normalize-space(.),'__NAME__')]/ancestor::div[contains(@class,'slds-form-element') or contains(@class,'output')][1]//*[@data-output-element-id='output-field']//span    # Replace __NAME__ with field name."
        self._variables["locTemplate_txt_deatilsField_cDetails"] = self.__locTemplate_txt_deatilsField_cDetails
        self.__locTemplate_txt_alternaateLabels_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[contains(.,'__NAME__')] and contains(@class,'output')]//*[@data-output-element-id='output-field']    # Replace __NAME__ with field name. Alternate lacator for special labels which are different between Bond22.0/3.0,like: Expertise/Expertise(WebMD)"
        self._variables["locTemplate_txt_alternaateLabels_cDetails"] = self.__locTemplate_txt_alternaateLabels_cDetails
        self.__locTemplate_text_fieldWithValue_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[.=\"__NAME__\"] and contains(@class,'output')]//*[@data-output-element-id='output-field' and contains(.,\"__VALUE__\")]    # Replace __NAME__ and __VALUE__ with field name and value."
        self._variables["locTemplate_text_fieldWithValue_cDetails"] = self.__locTemplate_text_fieldWithValue_cDetails
        self.__locTemplate_link_deatilsField_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[.='__NAME__'] and contains(@class,'output')]//*[@data-output-element-id='output-field']/a    # Replace __NAME__ with field name."
        self._variables["locTemplate_link_deatilsField_cDetails"] = self.__locTemplate_link_deatilsField_cDetails
        self.__locTemplate_btn_deatilsField_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[.//*[self::span or self::label][contains(normalize-space(.),'__NAME__')]]//ancestor::div[contains(@class,'slds-form-element')][1]//*[contains(@class,'test-id__inline-edit-trigger') or self::button[contains(@title,'Edit')] or self::a[contains(@title,'Edit')]]    # Replace __NAME__ with field name."
        self._variables["locTemplate_btn_deatilsField_cDetails"] = self.__locTemplate_btn_deatilsField_cDetails
        self.__locTemplate_checkBox_specificField_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[contains(.,'__NAME__')] and contains(@class,'output')]//div[@class='slds-form-element__control']//input[contains(@id,'checkbox')]       # Replace __NAME__ with field name."
        self._variables["locTemplate_checkBox_specificField_cDetails"] = self.__locTemplate_checkBox_specificField_cDetails
        self.__loc_block_infoMessage_cDetails = "css=span.toastMessage"
        self._variables["loc_block_infoMessage_cDetails"] = self.__loc_block_infoMessage_cDetails
        self.__locTemplate_link_relatedTo_cDetails = "xpath=//*[contains(@class,'active')]//*[contains(@class,'slds-form-element_readonly') and .//*[@title='Related To']]//a[.='__NUMBER__']     #Replace __NUMBER__ with related number"
        self._variables["locTemplate_link_relatedTo_cDetails"] = self.__locTemplate_link_relatedTo_cDetails
        self.__loc_txt_runTimeDisplayText_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[contains(@class,'flowruntimeBody')]//p"
        self._variables["loc_txt_runTimeDisplayText_cDetails"] = self.__loc_txt_runTimeDisplayText_cDetails
        self.__loc_txt_deatilsField_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[contains(@class,'primaryFieldRow')]"
        self._variables["loc_txt_deatilsField_cDetails"] = self.__loc_txt_deatilsField_cDetails
        self.__loc_link_adQuoteBuilder_cDetails = "xpath=//span[normalize-space(text())='Ad Quote builder']/ancestor::div[contains(@class,'slds-form-element')]//a[normalize-space(text())='Click here']"
        self._variables["loc_link_adQuoteBuilder_cDetails"] = self.__loc_link_adQuoteBuilder_cDetails
        self.__locTemplate_btn_image_cDetails = "xpath=//img[@alt='__NAME__']    # Replace __NAME__ with image name."
        self._variables["locTemplate_btn_image_cDetails"] = self.__locTemplate_btn_image_cDetails
        self.__locTemplate_btn_tab_cDetails = "xpath=//div[contains(@class,'oneContent active')]//a[@data-tab-value='__NAME__Tab'] | //div[contains(@class,'oneContent active')]//a[@data-tab-name='__NAME__Tab'] | //div[contains(@class,'oneContent active')]//li[@data-label='__NAME__']  #Replace __NAME__ with relatedLists or detail"
        self._variables["locTemplate_btn_tab_cDetails"] = self.__locTemplate_btn_tab_cDetails
        self.__locTemplate_btn_activeTab_cDetails = "xpath=//div[contains(@class,'oneContent active')]//li[contains(@class,'active')]//a[@*='__NAME__Tab']     #Replace __NAME__ with relatedLists or detail"
        self._variables["locTemplate_btn_activeTab_cDetails"] = self.__locTemplate_btn_activeTab_cDetails
        self.__locTemplate_block_editInputBox_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[./label[contains(.,'__NAME__')]]//__TYPE__    # Replace __NAME__ with field name."
        self._variables["locTemplate_block_editInputBox_cDetails"] = self.__locTemplate_block_editInputBox_cDetails
        self.__locTemplate_btn_sectionButton_cDetails = "xpath=//article[@aria-label='__SECTION__']//a[@title='__BUTTON__']   # Replace __SECTION__ with section name and __BUTTON__ with button name."
        self._variables["locTemplate_btn_sectionButton_cDetails"] = self.__locTemplate_btn_sectionButton_cDetails
        self.__locTemplate_btn_sectionExpand_cDetails = "xpath=//div[contains(@class,'oneContent active')]//button[contains(@class,'section-header-button') and contains(.,'__NAME__')]    # Replace __NAME__ with section name."
        self._variables["locTemplate_btn_sectionExpand_cDetails"] = self.__locTemplate_btn_sectionExpand_cDetails
        self.__loc_block_accountTxt_cDetails = "xpath=//div[contains(@class,'oneContent active')]//h1[.//*[contains(@class,'slds-page-header__title')]]//lightning-formatted-text|//div[contains(@class,'oneContent active')]//h1[.//*[contains(@class,'slds-page-header__title')]]//span[contains(@class,'uiOutputText')]"
        self._variables["loc_block_accountTxt_cDetails"] = self.__loc_block_accountTxt_cDetails
        self.__locTemplate_block_headFields_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[@slot='secondaryFields']//p[@title='__NAME__']    # Replace __NAME__ with field name."
        self._variables["locTemplate_block_headFields_cDetails"] = self.__locTemplate_block_headFields_cDetails
        self.__locTemplate_link_headFields_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[@slot='secondaryFields']//div[.//p[@title='__NAME__']]//a    # Replace __NAME__ with field name."
        self._variables["locTemplate_link_headFields_cDetails"] = self.__locTemplate_link_headFields_cDetails
        self.__locTemplate_btn_actionBtns_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[.='__NAME__']    # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_actionBtns_cDetails"] = self.__locTemplate_btn_actionBtns_cDetails
        self.__locTemplate_block_optionInDropdownMenu_cDetails = "xpath=//*[contains(@class,'slds-dropdown__item') and .//*[contains(.,'__TEXT__')]]//a    # Replace __TEXT__ with specific text in dropdown menu."
        self._variables["locTemplate_block_optionInDropdownMenu_cDetails"] = self.__locTemplate_block_optionInDropdownMenu_cDetails
        self.__loc_button_showMoreActions_cDetails = "xpath=//div[contains(@class,'oneContent active')]//li[contains(@class,'dropdown')]//button[not(contains(@class,'x-small'))]"
        self._variables["loc_button_showMoreActions_cDetails"] = self.__loc_button_showMoreActions_cDetails
        self.__locTemplate_link_quickLink_cDetails = "xpath=//div[contains(@class,'oneContent active')]//a[.//span[starts-with(normalize-space(.),'__LINK__')]]    # Replace __LINK__ with link name."
        self._variables["locTemplate_link_quickLink_cDetails"] = self.__locTemplate_link_quickLink_cDetails
        self.__locTemplate_linkTxt_quickLink_cDetails = "xpath=//div[contains(@class,'oneContent active')]//a[.//span[contains(.,'__LINK__')]]//span//slot    # Replace __LINK__ with link name."
        self._variables["locTemplate_linkTxt_quickLink_cDetails"] = self.__locTemplate_linkTxt_quickLink_cDetails
        self.__locTemplate_block_quickPopup_cDetails = "xpath=//div[@class='container' and .//h2[.='__NAME__']]    # Replace __NAME__ with popup name."
        self._variables["locTemplate_block_quickPopup_cDetails"] = self.__locTemplate_block_quickPopup_cDetails
        self.__loc_block_tableValue_cDetails = "xpath=(//div[@class='container']//tbody//tr/td[1]/following-sibling::*)"
        self._variables["loc_block_tableValue_cDetails"] = self.__loc_block_tableValue_cDetails
        self.__loc_link_showAll_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[contains(@data-component-id,'relatedListQuickLinksContainer')]//a[contains(.,'Show All')]"
        self._variables["loc_link_showAll_cDetails"] = self.__loc_link_showAll_cDetails
        self.__locTemplate_link_expandQuickLink_cDetails = "xpath=//div[contains(@class,'oneContent active')]//*[contains(@data-component-id,'relatedListQuickLinksContainer')]//a[contains(.,'__LINK__')]  # Replace __LINK__ with link name below qucik link"
        self._variables["locTemplate_link_expandQuickLink_cDetails"] = self.__locTemplate_link_expandQuickLink_cDetails
        self.__loc_block_hoverPanel_cDetails = "xpath=//div[contains(@class,'forceHoverPanel')]"
        self._variables["loc_block_hoverPanel_cDetails"] = self.__loc_block_hoverPanel_cDetails
        self.__locTemplate_btn_buttonInHoverPanel_cDetails = "xpath=//div[contains(@class,'forceHoverPanel')]//button[@title='__BTN__']  # Replace __BTN__ with the button name in hover panel."
        self._variables["locTemplate_btn_buttonInHoverPanel_cDetails"] = self.__locTemplate_btn_buttonInHoverPanel_cDetails
        self.__locTemplate_block_popup_cDetails = "xpath=//div[.//*[contains(.,'__NAME__')] and contains(@role,'dialog')]    # Replace __NAME__ with modal name."
        self._variables["locTemplate_block_popup_cDetails"] = self.__locTemplate_block_popup_cDetails
        self.__loc_checkbox_dontCreateAnOpportunity_cDetails = "xpath=//div[@class='opportunityCheckbox']//*[@id='opptyCheckBox']//input"
        self._variables["loc_checkbox_dontCreateAnOpportunity_cDetails"] = self.__loc_checkbox_dontCreateAnOpportunity_cDetails
        self.__locTemplate_block_convertedItem_cDetails = "xpath=//div[./div[.='__NAME__']]//div[@class='bodyConvertedItem']    # Replace __NAME__ with block name."
        self._variables["locTemplate_block_convertedItem_cDetails"] = self.__locTemplate_block_convertedItem_cDetails
        self.__locTemplate_link_lookup_cDetails = "${locTemplate_block_convertedItem_cDetails}//a[contains(@title,'__LINK__')]    # Replace __LINK__ with link name."
        self._variables["locTemplate_link_lookup_cDetails"] = self.__locTemplate_link_lookup_cDetails
        self.__loc_txt_blockTitle_cDetails = "xpath=(//div[contains(@class,'headerConvertedItem')])"
        self._variables["loc_txt_blockTitle_cDetails"] = self.__loc_txt_blockTitle_cDetails
        self.__loc_block_address_cDetails = "xpath=//div[contains(@class,'oneContent active')]//div[.//span[.='Address']][contains(@class,'form-element')]//a"
        self._variables["loc_block_address_cDetails"] = self.__loc_block_address_cDetails
        self.__locTemplate_block_sections_cDetails = "xpath=//h2[contains(@class,'slds-card__header-title')]/a[./span[.='__NAME__']]   # Replace __NAME__ with section name."
        self._variables["locTemplate_block_sections_cDetails"] = self.__locTemplate_block_sections_cDetails
        self.__locTemplate_btn_viewAllInSection_cDetails = "xpath=//article[.//h2[contains(@class,'slds-card__header-title')]//a[./span[.='__NAME__']]]//span[@class='view-all-label']    # Replace __NAME__ with section name."
        self._variables["locTemplate_btn_viewAllInSection_cDetails"] = self.__locTemplate_btn_viewAllInSection_cDetails
        self.__locTemplate_btn_sectionNew_cDetails = "xpath=//div[contains(@class,'slds-media--center') and .//a[./span[.='__NAME__']]]//button[@name='New']   # Replace __NAME__ with section name."
        self._variables["locTemplate_btn_sectionNew_cDetails"] = self.__locTemplate_btn_sectionNew_cDetails
        self.__locTemplate_block_sectionRow_cDetails = "xpath=//article[contains(@class,'slds-card') and .//a[./span[.='__NAME__']]]//tbody/tr   # Replace __NAME__ with section name."
        self._variables["locTemplate_block_sectionRow_cDetails"] = self.__locTemplate_block_sectionRow_cDetails
        self.__loc_btn_activitySave_cDetails = "xpath=//div[contains(@class,'active')]//div[contains(@class,'bottomBarRight')]//span[.='Save']  # Replace __NAME__ with button in Activity section, eg. Save."
        self._variables["loc_btn_activitySave_cDetails"] = self.__loc_btn_activitySave_cDetails
        self.__locTemplate_link_event_cDetails = "css=.Event a[title='__TITLE__']   # Replace __TITLE__ with specific event's title, eg. Meeting."
        self._variables["locTemplate_link_event_cDetails"] = self.__locTemplate_link_event_cDetails
        self.__loc_block_activeItemHeader_cDetails = "css=.tabs__item.active a.tabHeader"
        self._variables["loc_block_activeItemHeader_cDetails"] = self.__loc_block_activeItemHeader_cDetails
        self.__loc_link_subjectLink_cDetails = "css=.subjectLink"
        self._variables["loc_link_subjectLink_cDetails"] = self.__loc_link_subjectLink_cDetails
        self.__loc_activityActionButton = "xpath=(//button[@title='__NAME__'])[last()]    # Replace __NAME__ with the button's title (\"Log a Call\", \"New Task\", \"New Event\")"
        self._variables["loc_activityActionButton"] = self.__loc_activityActionButton
        self.__loc_button_hierarchyButton_cDetails = "xpath=//button[@title='View Account Hierarchy']"
        self._variables["loc_button_hierarchyButton_cDetails"] = self.__loc_button_hierarchyButton_cDetails
        self.__loc_button_closeHover_cDetails = "//div[contains(@class,'HoverPanel')]//button[@title='Close']"
        self._variables["loc_button_closeHover_cDetails"] = self.__loc_button_closeHover_cDetails
        self.__locTemplate_block_checkbox_cDetails = "xpath=//label[@class='slds-checkbox__label']/span[contains(text(), '__NAME__')]"
        self._variables["locTemplate_block_checkbox_cDetails"] = self.__locTemplate_block_checkbox_cDetails
        self.__locTemplate_btn_docusignPopup_cDetails = "xpath=//button[contains(text(), '__NAME__')]    # Replace __NAME__ with button name in docusign popup."
        self._variables["locTemplate_btn_docusignPopup_cDetails"] = self.__locTemplate_btn_docusignPopup_cDetails
        self.__loc_text_networkIssue_cDetails = "xpath=//p[contains(text(),'Unfortunately, there was a problem. Please try again.')]"
        self._variables["loc_text_networkIssue_cDetails"] = self.__loc_text_networkIssue_cDetails

    def verify_details_page_by_name_loaded(self, txt_name= None):
        '''Verify Details Page By Name Loaded - MIGRATED\nVerify whether the details page by name loaded or not.\n*Argument:*\n- ${txt_name} - Text of page name.'''
        self._log_keyword_start("Verify Details Page By Name Loaded")
        self.set_var("txt_name", txt_name)

        self._log_step("${tabList}    Create List    Credit Notes    Debit Notes    Event    Order    Contract")
        _result = self.run_step("Create List", "Credit Notes", "Debit Notes", "Event", "Order", "Contract")
        self.set_var("tabList", _result)
        self._log_step("${status}    Run Keyword And Return Status    List Should Contain Value    ${tabList}    ${txt_name}")
        _result = self.run_step("Run Keyword And Return Status", "List Should Contain Value", "${tabList}", "${txt_name}")
        self.set_var("status", _result)
        self._log_step("${block_pageContent_cDetails}    Replace String    ${locTemplate_block_pageContent_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_pageContent_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_pageContent_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    80s    2s   Wait Until Element Is Visible     ${block_pageContent_cDetails}    ${WAIT}    The '${txt_name}' details page is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "80s", "2s", "Wait Until Element Is Visible", "${block_pageContent_cDetails}", "${WAIT}", "The '${txt_name}' details page is not visible.")
        self._log_step("Run Keyword If    not ${status}    Wait Until Keyword Succeeds    15mins    2   Wait Until Element Is Visible     ${loc_txt_deatilsField_cDetails}    ${WAIT}    The details section on details page is not visible.")
        self.run_step("Run Keyword If", "not ${status}", "Wait Until Keyword Succeeds", "15mins", "2", "Wait Until Element Is Visible", "${loc_txt_deatilsField_cDetails}", "${WAIT}", "The details section on details page is not visible.")
        return None

    def is_network_issue_displayed_on_details_page(self):
        '''Is Network Issue Displayed On Details Page - MIGRATED\nReturns a boolean indicating whether the network issue is displayed or not.\n*Returns:*\n- ${isDisplayed} - (Boolean) True if the network issue is displayed. False otherwise.'''
        self._log_keyword_start("Is Network Issue Displayed On Details Page")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_text_networkIssue_cDetails}    ${WAIT}    The network issue is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_text_networkIssue_cDetails}", "${WAIT}", "The network issue is not visible.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        return None

    def click_specific_field_edit_button_on_details_page(self, txt_name= None, *_):
        '''Click Specific Field Edit Button On Details Page - MIGRATED\nClick the edit button of specific field by name on details page.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Specific Field Edit Button On Details Page")
        self.set_var("txt_name", txt_name)
        debug_trail = []

        def _debug(message: str) -> None:
            debug_trail.append(message)
            self.logger.info("[SSD-DEBUG] %s", message)

        _debug(f"start field={txt_name}")
        self._log_step("${field_block_cDetails}    Replace String    ${locTemplate_txt_deatilsField_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_txt_deatilsField_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("field_block_cDetails", _result)
        self._log_step("${btn_deatilsField_cDetails}    Replace String    ${locTemplate_btn_deatilsField_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_deatilsField_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("btn_deatilsField_cDetails", _result)
        exact_field_edit_selector = (
            f"xpath=//div[contains(@class,'oneContent active')]//*[.//span[normalize-space()='{txt_name}']]"
            " /ancestor::div[contains(@class,'slds-form-element')][1]"
            "//*[contains(@class,'test-id__inline-edit-trigger') or self::button[@title='Edit'] or self::a[@title='Edit']]"
        ).replace(" ] /ancestor", "] /ancestor")

        def _scroll_field_label_into_view(scope) -> bool:
            try:
                return bool(scope.evaluate(
                    """
                    (fieldName) => {
                        const normalize = (value) => (value || '').replace(/\s+/g, ' ').trim();
                        const matches = Array.from(document.querySelectorAll('span, label, div, p')).filter((element) => {
                            return normalize(element.textContent).includes(fieldName);
                        });

                        for (const element of matches) {
                            const row = element.closest('.slds-form-element, .output, [class*="form-element"], [class*="output"]') || element.parentElement;
                            if (!row) continue;
                            row.scrollIntoView({ block: 'center', inline: 'nearest' });
                            const button = row.querySelector("[title*='Edit'], button, a, [class*='inline-edit-trigger']");
                            if (button) {
                                button.scrollIntoView({ block: 'center', inline: 'nearest' });
                            }
                            return true;
                        }

                        return false;
                    }
                    """,
                    txt_name,
                ))
            except Exception:
                return False

        def _scroll_section_into_view(scope, section_name: str) -> bool:
            try:
                return bool(scope.evaluate(
                    """
                    (name) => {
                        const normalize = (value) => (value || '').replace(/\s+/g, ' ').trim().toLowerCase();
                        const section = Array.from(document.querySelectorAll('h1, h2, h3, h4, span, div')).find((element) => {
                            return normalize(element.textContent) === normalize(name);
                        });
                        if (!section) return false;
                        section.scrollIntoView({ block: 'center', inline: 'nearest' });
                        return true;
                    }
                    """,
                    section_name,
                ))
            except Exception:
                return False

        field_scrolled = False
        for scope in [self.page, *self.page.frames]:
            if _scroll_field_label_into_view(scope):
                field_scrolled = True
                _debug("field-label-scroll success")
                break

        if not field_scrolled:
            _debug("field-label-scroll failed, trying section fallback: Account Information")
            for scope in [self.page, *self.page.frames]:
                if _scroll_section_into_view(scope, "Account Information"):
                    _debug("section-scroll success: Account Information")
                    break

        # Required interaction sequence for flaky Lightning fields.
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        _debug("executed Scroll Through Page")

        # Avoid Robot-level Scroll To Element here; it can block for minutes.
        # Use short Playwright scroll attempts instead.
        for scope in [self.page, *self.page.frames]:
            try:
                scope.locator(self.get_var("field_block_cDetails")).first.scroll_into_view_if_needed(timeout=2000)
            except Exception:
                pass
            try:
                scope.locator(exact_field_edit_selector).first.scroll_into_view_if_needed(timeout=2000)
            except Exception:
                pass

        modal_selectors = [
            "[role='dialog']",
            ".slds-modal",
            ".modal-container",
            ".forceRecordEdit",
        ]

        def _is_edit_surface_open() -> bool:
            for selector in modal_selectors:
                try:
                    if self.page.locator(selector).filter(has_text="Save").first.is_visible(timeout=500):
                        return True
                except Exception:
                    pass
                try:
                    if self.page.locator(selector).first.is_visible(timeout=500):
                        return True
                except Exception:
                    pass
            return False

        # Fast path: emulate manual interaction by finding the exact row label,
        # hovering it, and clicking an edit trigger in the same row via DOM.
        for attempt in range(1, 4):
            for scope in [self.page, *self.page.frames]:
                try:
                    clicked = scope.evaluate(
                    """
                    (fieldName) => {
                        const normalize = (value) => (value || '').replace(/\s+/g, ' ').trim();
                        const labels = Array.from(document.querySelectorAll('span, label, div')).filter((el) => {
                            return normalize(el.textContent) === normalize(fieldName);
                        });

                        for (const label of labels) {
                            const row = label.closest('.slds-form-element, .output, [class*="form-element"], [class*="field"]') || label.parentElement;
                            if (!row) continue;

                            row.scrollIntoView({ block: 'center', inline: 'nearest' });
                            try {
                                row.dispatchEvent(new MouseEvent('mouseenter', { bubbles: true }));
                                row.dispatchEvent(new MouseEvent('mousemove', { bubbles: true }));
                                row.dispatchEvent(new MouseEvent('mouseover', { bubbles: true }));
                            } catch (_) {}

                            const triggers = Array.from(row.querySelectorAll(
                                "[title='Edit'], button[title='Edit'], a[title='Edit'], [class*='inline-edit-trigger'], [aria-label*='Edit']"
                            ));

                            for (const trigger of triggers) {
                                try {
                                    trigger.scrollIntoView({ block: 'center', inline: 'nearest' });
                                    trigger.click();
                                    return true;
                                } catch (_) {}
                            }
                        }

                        return false;
                    }
                    """,
                    txt_name,
                )
                    if clicked:
                        self.page.wait_for_timeout(700)
                        if _is_edit_surface_open():
                            _debug(f"dom-row hover+click strategy opened edit surface attempt={attempt}")
                            return None
                        _debug(f"dom-row hover+click strategy clicked but edit surface not open attempt={attempt}")
                except Exception as exc:
                    _debug(f"dom-row hover+click strategy failed attempt={attempt} error={type(exc).__name__}: {str(exc)[:180]}")
            if _is_edit_surface_open():
                _debug(f"edit surface detected after dom-row attempt loop attempt={attempt}")
                return None
            self.page.wait_for_timeout(300)

        visible_field_targets = [
            f"xpath=//div[contains(@class,'oneContent active')]//*[self::span or self::label][contains(normalize-space(.),'{txt_name}')]/ancestor::div[contains(@class,'slds-form-element')][1]",
            f"xpath=//div[contains(@class,'oneContent active')]//*[self::span or self::label][contains(normalize-space(.),'{txt_name}')]",
            self.get_var("field_block_cDetails"),
        ]

        primary_edit_selectors = [
            exact_field_edit_selector,
            f"xpath=//div[contains(@class,'oneContent active')]//span[normalize-space()='{txt_name}']/ancestor::div[contains(@class,'slds-form-element')][1]//*[contains(@class,'test-id__inline-edit-trigger') or self::button[@title='Edit'] or self::a[@title='Edit']]",
        ]

        for scope in [self.page, *self.page.frames]:
            for selector in primary_edit_selectors:
                try:
                    trigger = scope.locator(selector).first
                    trigger.wait_for(state="visible", timeout=5000)
                    trigger.scroll_into_view_if_needed(timeout=2000)
                    try:
                        trigger.click(timeout=3000)
                    except Exception:
                        trigger.click(force=True, timeout=3000)
                    self.page.wait_for_timeout(1000)
                    if _is_edit_surface_open():
                        _debug(f"primary-edit-selector opened edit surface selector={selector}")
                        return None
                    _debug(f"primary-edit-selector click did not open edit surface selector={selector}")
                except Exception as exc:
                    _debug(f"primary-edit-selector failed selector={selector} error={type(exc).__name__}: {str(exc)[:180]}")

        for scope in [self.page, *self.page.frames]:
            for target_selector in visible_field_targets:
                try:
                    target = scope.locator(target_selector).first
                    target.wait_for(state="visible", timeout=3000)
                    target.scroll_into_view_if_needed(timeout=2000)
                    try:
                        target.dblclick(timeout=2000)
                    except Exception:
                        try:
                            target.click(timeout=2000)
                        except Exception:
                            target.click(force=True, timeout=2000)
                    self.page.wait_for_timeout(1000)
                    if _is_edit_surface_open():
                        _debug(f"visible-target click opened edit surface selector={target_selector}")
                        return None
                except Exception:
                    continue
        _debug("visible-target click strategy exhausted")

        hover_targets = [
            self.get_var("field_block_cDetails"),
            f"xpath=//div[contains(@class,'oneContent active')]//*[contains(normalize-space(),'{txt_name}')]",
            f"xpath=//span[normalize-space()='{txt_name}']",
        ]
        for scope in [self.page, *self.page.frames]:
            for hover_target in hover_targets:
                try:
                    target = scope.locator(hover_target).first
                    target.scroll_into_view_if_needed()
                    target.hover(timeout=5000)
                except Exception:
                    continue
        _debug("hover strategy attempted")

        fallback_selectors = [
            f"xpath=//div[contains(@class,'oneContent active')]//*[.//span[normalize-space()='{txt_name}']]/ancestor::div[contains(@class,'slds-form-element')][1]//*[contains(@class,'test-id__inline-edit-trigger') or self::button[@title='Edit'] or self::a[@title='Edit']]",
            f"xpath=//div[contains(@class,'oneContent active')]//span[normalize-space()='{txt_name}']/ancestor::div[contains(@class,'slds-form-element')][1]//*[contains(@class,'test-id__inline-edit-trigger') or self::button[@title='Edit'] or self::a[@title='Edit']]",
            f"xpath=//div[contains(@class,'oneContent active')]//*[contains(normalize-space(),'{txt_name}') and (contains(@class,'slds-form-element') or contains(@class,'slds-form-element_edit') or contains(@class,'output'))]//*[contains(@class,'test-id__inline-edit-trigger') or self::button[contains(@title,'Edit')] or self::a[contains(@title,'Edit')]]",
            f"xpath=//div[contains(@class,'oneContent active')]//div[.//span[normalize-space()='{txt_name}'] and (contains(@class,'slds-form-element_edit') or contains(@class,'slds-form-element'))]//*[contains(@class,'test-id__inline-edit-trigger') or self::button[contains(@title,'Edit')] or self::a[contains(@title,'Edit')]]",
            f"xpath=//div[contains(@class,'oneContent active')]//button[@title='Edit' and ancestor::div[.//span[normalize-space()='{txt_name}']]]",
            f"xpath=//div[contains(@class,'oneContent active')]//*[contains(@class,'test-id__inline-edit-trigger') and ancestor::div[.//span[normalize-space()='{txt_name}']]]",
        ]

        for scope in [self.page, *self.page.frames]:
            for fallback_selector in fallback_selectors:
                try:
                    locator = scope.locator(fallback_selector)
                    locator.first.wait_for(state="visible", timeout=8000)
                    locator.first.scroll_into_view_if_needed()
                    locator.first.click(timeout=8000)
                    self.page.wait_for_timeout(1000)
                    if _is_edit_surface_open():
                        _debug(f"fallback-selector click succeeded selector={fallback_selector}")
                        return None
                    _debug(f"fallback-selector click did not open edit surface selector={fallback_selector}")
                except Exception as exc:
                    _debug(f"fallback-selector failed selector={fallback_selector} error={type(exc).__name__}: {str(exc)[:180]}")
                    continue

        for scope in [self.page, *self.page.frames]:
            try:
                clicked = scope.evaluate(
                    """
                    (fieldName) => {
                        const isVisible = (el) => {
                            if (!el) return false;
                            const style = window.getComputedStyle(el);
                            if (style.visibility === 'hidden' || style.display === 'none') return false;
                            const rect = el.getBoundingClientRect();
                            return rect.width > 0 && rect.height > 0;
                        };

                        const labels = Array.from(document.querySelectorAll('span, label, div')).filter((el) => {
                            const text = (el.textContent || '').replace(/\\s+/g, ' ').trim();
                            return text === fieldName;
                        });

                        for (const label of labels) {
                            label.scrollIntoView({ block: 'center', inline: 'nearest' });
                            const root = label.closest('.slds-form-element, .output, [class*="form-element"], [class*="field"]') || label.parentElement;
                            if (!root) continue;
                            const candidates = Array.from(root.querySelectorAll(
                                "[title='Edit'], button[title='Edit'], a[title='Edit'], [aria-label*='Edit'], [class*='inline-edit-trigger'], button.slds-button_icon, button.slds-button_icon-border-filled"
                            ));
                            for (const button of candidates) {
                                if (!isVisible(button)) continue;
                                button.scrollIntoView({ block: 'center', inline: 'nearest' });
                                button.click();
                                return true;
                            }
                        }
                        return false;
                    }
                    """,
                    txt_name,
                )
                if clicked:
                    _debug("dom-evaluate click strategy succeeded")
                    return None
            except Exception as exc:
                _debug(f"dom-evaluate click strategy failed error={type(exc).__name__}: {str(exc)[:180]}")
                continue

        # Final quick fallback: direct click with short timeout; fail fast with context.
        for scope in [self.page, *self.page.frames]:
            try:
                locator = scope.locator(exact_field_edit_selector).first
                locator.scroll_into_view_if_needed(timeout=2000)
                locator.click(timeout=3000)
                if _is_edit_surface_open():
                    _debug("final-direct-click strategy succeeded")
                    return None
                _debug("final-direct-click strategy did not open edit surface")
            except Exception as exc:
                _debug(f"final-direct-click strategy failed error={type(exc).__name__}: {str(exc)[:180]}")
                continue

        if debug_trail:
            self.logger.warning("[SSD-DEBUG-TRAIL] %s", " | ".join(debug_trail[-20:]))
        raise AssertionError(f"Could not open edit for field '{txt_name}' on Opportunity details page.")

    def get_field_value_by_name_on_details_page(self, txt_name= None, needfetch= "${True}", needvisible= "${True}", isfetchleft= "${True}"):
        '''Get Field Value By Name On Details Page - MIGRATED\nGet the text of specific field by name on details page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${value} - The text of field value.'''
        self._log_keyword_start("Get Field Value By Name On Details Page")
        self.set_var("txt_name", txt_name)
        self.set_var("needfetch", needfetch)
        self.set_var("needvisible", needvisible)
        self.set_var("isfetchleft", isfetchleft)
        self._log_step("${locator}=    Set Variable If   '${txt_name}'=='Expertise'    ${locTemplate_txt_alternaateLabels_cDetails}    ${locTemplate_txt_deatilsField_cDetails}")
        _result = self.run_step("Set Variable If", "'${txt_name}'=='Expertise'", "${locTemplate_txt_alternaateLabels_cDetails}", "${locTemplate_txt_deatilsField_cDetails}")
        self.set_var("locator", _result)
        self._log_step("${txt_deatilsField_cDetails}    Replace String    ${locator}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locator}", "__NAME__", "${txt_name}")
        self.set_var("txt_deatilsField_cDetails", _result)
        self._log_step("${status} =    Run Keyword And Return Status    Wait Until Keyword Succeeds    120s    2s    Page Should Contain Element     ${txt_deatilsField_cDetails}    The value of '${txt_name}' is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "120s", "2s", "Page Should Contain Element", "${txt_deatilsField_cDetails}", "The value of '${txt_name}' is not visible.")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}     Return From Keyword    ${EMPTY}")
        self.run_step("Run Keyword If", "not ${status}", "Return From Keyword", "${EMPTY}")
        self._log_step("Scroll To Bottom Of Page")
        self.run_step("Scroll To Bottom Of Page")
        self._log_step("Run Keyword And Ignore Error    Scroll To Element    ${txt_deatilsField_cDetails}    false")
        self.run_step("Run Keyword And Ignore Error", "Scroll To Element", "${txt_deatilsField_cDetails}", "false")
        self._log_step("${isVisible}    Run Keyword If    ${needVisible}    Run Keyword And Return Status    Wait Until Keyword Succeeds    120s    2s    Wait Until Element Is Visible    ${txt_deatilsField_cDetails}    ${WAIT}    The text of field '${txt_name}' is not visilbe on Details page.")
        _result = self.run_step("Run Keyword If", "${needVisible}", "Run Keyword And Return Status", "Wait Until Keyword Succeeds", "120s", "2s", "Wait Until Element Is Visible", "${txt_deatilsField_cDetails}", "${WAIT}", "The text of field '${txt_name}' is not visilbe on Details page.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible}    ${Empty}")
        self.run_step("Return From Keyword If", "not ${isVisible}", "${Empty}")
        self._log_step("${txt_value}    Wait Until Keyword Succeeds     2m    2s    Get Text    ${txt_deatilsField_cDetails}")
        _result = self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Get Text", "${txt_deatilsField_cDetails}")
        self.set_var("txt_value", _result)
        self._log_step("${value}   Run Keyword If    ${needFetch} and ${isFetchLeft}    Fetch From Left    ${txt_value}   \\n    ELSE IF ${needFetch} and not ${isFetchLeft} Fetch From Right ${txt_value} \\n    ELSE Set Variable ${txt_value}")
        _result = self.run_step("Run Keyword If", "${needFetch} and ${isFetchLeft}", "Fetch From Left", "${txt_value}", "\\n", "ELSE IF ${needFetch} and not ${isFetchLeft} Fetch From Right ${txt_value} \\n", "ELSE Set Variable ${txt_value}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def click_field_value_by_name_on_details_page(self, txt_name= None):
        '''Click Field Value By Name On Details Page - MIGRATED\nClick the specific field link by name on details page.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Click Field Value By Name On Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${txt_deatilsField_cDetails}    Replace String    ${locTemplate_txt_deatilsField_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_txt_deatilsField_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("txt_deatilsField_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${txt_deatilsField_cDetails}    ${WAIT}    The value of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${txt_deatilsField_cDetails}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self._log_step("Click Element     ${txt_deatilsField_cDetails}")
        self.run_step("Click Element", "${txt_deatilsField_cDetails}")
        return None

    def confirm_field_with_specific_value_is_displayed_on_details_page(self, txt_field= None, txt_value= None):
        '''Confirm Field With Specific Value Is Displayed On Details Page - MIGRATED\nVerify the field with specific value is displayed or not.\n*Arguments:*\n- ${txt_field} - Text of field name.\n- ${txt_value} - Text of field value.'''
        self._log_keyword_start("Confirm Field With Specific Value Is Displayed On Details Page")
        self.set_var("txt_field", txt_field)
        self.set_var("txt_value", txt_value)
        self._log_step("${text_fieldWithValue_cDetails}    Replace String    ${locTemplate_text_fieldWithValue_cDetails}    __NAME__    ${txt_field}")
        _result = self.run_step("Replace String", "${locTemplate_text_fieldWithValue_cDetails}", "__NAME__", "${txt_field}")
        self.set_var("text_fieldWithValue_cDetails", _result)
        self._log_step("${loc_text_fieldWithValue}    Replace String    ${text_fieldWithValue_cDetails}    __VALUE__    ${txt_value}")
        _result = self.run_step("Replace String", "${text_fieldWithValue_cDetails}", "__VALUE__", "${txt_value}")
        self.set_var("loc_text_fieldWithValue", _result)
        self._log_step("Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${loc_text_fieldWithValue}    ${WAIT}    The '${txt_value}' value of '${txt_field}' field is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_text_fieldWithValue}", "${WAIT}", "The '${txt_value}' value of '${txt_field}' field is not visible.")
        return None

    def get_value_for_specific_field_list_on_details_page(self, fieldlist= None, isfetchleft= "${True}"):
        '''Get Value For Specific Field List On Details Page - MIGRATED\nGet the text of specific field by name on details page.\n*Argument:*\n- ${fieldList} - List of field name.\n*Returns:*\n- ${valueList} - The list of field value.'''
        self._log_keyword_start("Get Value For Specific Field List On Details Page")
        self.set_var("fieldlist", fieldlist)
        self.set_var("isfetchleft", isfetchleft)
        self._log_step("${valueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("valueList", _result)
        self._log_step("FOR    ${item}    IN    @{fieldList}")
        self.run_step("FOR", "${item}", "IN", "@{fieldList}")
        self._log_step("${value}    Get Field Value By Name On Details Page    ${item}    ${True}    ${True}    ${isFetchLeft}")
        _result = self.run_step("Get Field Value By Name On Details Page", "${item}", "${True}", "${True}", "${isFetchLeft}")
        self.set_var("value", _result)
        self._log_step("${value}    Set Variable If    '${item}'=='Phone'    ${value.replace('(','').replace(')${SPACE}','').replace('-','')}    ${value}")
        _result = self.run_step("Set Variable If", "'${item}'=='Phone'", "${value.replace('(','').replace(')${SPACE}','').replace('-','')}", "${value}")
        self.set_var("value", _result)
        self._log_step("Append To List    ${valueList}    ${value}")
        self.run_step("Append To List", "${valueList}", "${value}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${valueList}")
        self.run_step("Return From Keyword", "${valueList}")
        return None

    def confirm_popup_by_name_is_displayed_in_details_page(self, txt_name= None):
        '''Confirm Popup By Name Is Displayed In Details Page - MIGRATED\nVerify whether the modal with given is displayed in details page or not.\n*Argument:*\n- ${txt_name} - Text of modal name.'''
        self._log_keyword_start("Confirm Popup By Name Is Displayed In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_popup_cDetails}    Replace String    ${locTemplate_block_popup_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_popup_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_popup_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    3m    2s    Wait Until Element Is Visible     ${block_popup_cDetails}    ${WAIT}    The '${txt_name}' popup is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "3m", "2s", "Wait Until Element Is Visible", "${block_popup_cDetails}", "${WAIT}", "The '${txt_name}' popup is not visible.")
        return None

    def is_dont_create_an_opportunity_upon_conversion_checkbox_checked_in_details_page(self):
        '''Is Dont Create An Opportunity Upon Conversion Checkbox Checked In Details Page - MIGRATED\nReturns a boolean indicating whether the checkbox is checked or not.\n*Returns:*\n- ${isChecked} - (Boolean) True if the checkbox is checked. False otherwise.'''
        self._log_keyword_start("Is Dont Create An Opportunity Upon Conversion Checkbox Checked In Details Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_checkbox_dontCreateAnOpportunity_cDetails}    ${WAIT}    The checkbox of Don't create an opportunity upon conversion is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_checkbox_dontCreateAnOpportunity_cDetails}", "${WAIT}", "The checkbox of Don't create an opportunity upon conversion is not visible.")
        self._log_step("Scroll To Element    ${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        self.run_step("Scroll To Element", "${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        self._log_step("${isChecked}    Run Keyword And Return Status    Checkbox Should Be Selected    ${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        _result = self.run_step("Run Keyword And Return Status", "Checkbox Should Be Selected", "${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        self.set_var("isChecked", _result)
        self._log_step("Return From Keyword    ${isChecked}")
        self.run_step("Return From Keyword", "${isChecked}")
        return None

    def click_checkbox_of_dont_create_an_opportunity_upon_conversion_in_details_page(self):
        '''Click Checkbox Of Dont Create An Opportunity Upon Conversion In Details Page - MIGRATED\nClick the checkbox of Don't create an opportunity upon conversion field in details page.'''
        self._log_keyword_start("Click Checkbox Of Dont Create An Opportunity Upon Conversion In Details Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_checkbox_dontCreateAnOpportunity_cDetails}    ${WAIT}    The checkbox of Don't create an opportunity upon conversion is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_checkbox_dontCreateAnOpportunity_cDetails}", "${WAIT}", "The checkbox of Don't create an opportunity upon conversion is not visible.")
        self._log_step("Scroll To Element    ${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        self.run_step("Scroll To Element", "${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        self._log_step("Click Element Using Javascript    ${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_checkbox_dontCreateAnOpportunity_cDetails}")
        return None

    def confirm_specific_block_by_name_is_displayed_in_details_page(self, txt_name= None):
        '''Confirm Specific Block By Name Is Displayed In Details Page - MIGRATED\nVerify whether the block with given is displayed in details page or not.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Block By Name Is Displayed In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_convertedItem_cDetails}    Replace String    ${locTemplate_block_convertedItem_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_convertedItem_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_convertedItem_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${block_convertedItem_cDetails}    ${WAIT}    The '${txt_name}' block is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_convertedItem_cDetails}", "${WAIT}", "The '${txt_name}' block is not visible.")
        return None

    def confirm_specific_section_is_displayed_in_details_page(self, txt_name= None):
        '''Confirm Specific Section Is Displayed In Details Page - MIGRATED\nVerify whether the section is displayed in details page or not.\n*Argument:*\n- ${txt_name} - Text of section name.'''
        self._log_keyword_start("Confirm Specific Section Is Displayed In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_sections_cDetails}    Replace String    ${locTemplate_block_sections_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_sections_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_sections_cDetails", _result)
        self._log_step("Scroll To Element     ${block_sections_cDetails}")
        self.run_step("Scroll To Element", "${block_sections_cDetails}")
        self._log_step("Wait Until Element Is Visible     ${block_sections_cDetails}    ${WAIT}    The '${txt_name}' section is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_sections_cDetails}", "${WAIT}", "The '${txt_name}' section is not visible.")
        return None

    def click_view_all_button_in_specific_section_in_details_page(self, txt_name= None):
        '''Click View All Button In Specific Section In Details Page - MIGRATED\nClick View ALl link under the specific section by name with given in converted popup.\n*Argument:*\n- ${txt_name} - Text of section name.'''
        self._log_keyword_start("Click View All Button In Specific Section In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_viewAllInSection_cDetails}    Set Variable    ${locTemplate_btn_viewAllInSection_cDetails.replace('__NAME__','${txt_name}')}")
        _result = self.run_step("Set Variable", "${locTemplate_btn_viewAllInSection_cDetails.replace('__NAME__','${txt_name}')}")
        self.set_var("btn_viewAllInSection_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    2min    2s    Wait Until Element Is Visible     ${btn_viewAllInSection_cDetails}    ${WAIT}    The '${txt_name}' section View All button is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2min", "2s", "Wait Until Element Is Visible", "${btn_viewAllInSection_cDetails}", "${WAIT}", "The '${txt_name}' section View All button is not visible.")
        self._log_step("Scroll To Element    ${btn_viewAllInSection_cDetails}")
        self.run_step("Scroll To Element", "${btn_viewAllInSection_cDetails}")
        self._log_step("Click Element Using Javascript    ${btn_viewAllInSection_cDetails}")
        self.run_step("Click Element Using Javascript", "${btn_viewAllInSection_cDetails}")
        return None

    def click_section_header_link_by_name_in_details_page(self, txt_link= None):
        '''Click Section Header Link By Name In Details Page - MIGRATED\nClick the section header link in Details page.\n*Argument(s):*\n- ${txt_link} - Header link of the section.'''
        self._log_keyword_start("Click Section Header Link By Name In Details Page")
        self.set_var("txt_link", txt_link)
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("${block_sections_cDetails}    Replace String    ${locTemplate_block_sections_cDetails}    __NAME__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_block_sections_cDetails}", "__NAME__", "${txt_link}")
        self.set_var("block_sections_cDetails", _result)
        self._log_step("Scroll To Element     ${block_sections_cDetails}")
        self.run_step("Scroll To Element", "${block_sections_cDetails}")
        self._log_step("Wait Until Element Is Visible     ${block_sections_cDetails}    ${WAIT}    The '${txt_link}' section link is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_sections_cDetails}", "${WAIT}", "The '${txt_link}' section link is not visible.")
        self._log_step("Click Element Using Javascript   ${block_sections_cDetails}")
        self.run_step("Click Element Using Javascript", "${block_sections_cDetails}")
        return None

    def confirm_link_by_name_in_specific_section_in_details_page(self, txt_name= None, txt_link= None):
        '''Confirm Link By Name In Specific Section In Details Page - MIGRATED\nConfirm specific link under the section by name with given in converted popup.\n*Argument:*\n- ${txt_name} - Text of converted section name.\n- ${txt_link} - Text of link name.'''
        self._log_keyword_start("Confirm Link By Name In Specific Section In Details Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_link", txt_link)
        self._log_step("${link_lookup}    Replace String    ${locTemplate_link_lookup_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_lookup_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("link_lookup", _result)
        self._log_step("${link_lookup}    Replace String    ${link_lookup}    __LINK__    ${txt_link}")
        _result = self.run_step("Replace String", "${link_lookup}", "__LINK__", "${txt_link}")
        self.set_var("link_lookup", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Wait Until Element Is Visible     ${link_lookup}    ${WAIT}    The link '${txt_link}' in '${txt_name}' section is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Wait Until Element Is Visible", "${link_lookup}", "${WAIT}", "The link '${txt_link}' in '${txt_name}' section is not visible.")
        return None

    def click_link_by_name_in_specific_section_in_details_page(self, txt_name= None, txt_link= None):
        '''Click Link By Name In Specific Section In Details Page - MIGRATED\nClick specific link under the section by name with given in converted popup.\n*Argument:*\n- ${txt_name} - Text of converted section name.\n- ${txt_link} - Text of link name.'''
        self._log_keyword_start("Click Link By Name In Specific Section In Details Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_link", txt_link)
        self._log_step("${link_lookup_cDetails}    Set Variable    ${locTemplate_link_lookup_cDetails.replace('__NAME__','${txt_name}').replace('__LINK__','${txt_link}')}")
        _result = self.run_step("Set Variable", "${locTemplate_link_lookup_cDetails.replace('__NAME__','${txt_name}').replace('__LINK__','${txt_link}')}")
        self.set_var("link_lookup_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Wait Until Element Is Visible     ${link_lookup_cDetails}    ${WAIT}    The link '${txt_link}' in '${txt_name}' section is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Wait Until Element Is Visible", "${link_lookup_cDetails}", "${WAIT}", "The link '${txt_link}' in '${txt_name}' section is not visible.")
        self._log_step("Click Element Using Javascript    ${link_lookup_cDetails}")
        self.run_step("Click Element Using Javascript", "${link_lookup_cDetails}")
        return None

    def get_link_text_in_specific_field_in_details_page(self, txt_name= None):
        '''Get Link Text In Specific Field In Details Page - MIGRATED\nGet the text of specific field by name on details page.\n*Argument:*\n- ${txt_name} - Text of field name.\n*Returns:*\n- ${txt_value} - The text of field value.'''
        self._log_keyword_start("Get Link Text In Specific Field In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${link_deatilsField_cDetails}    Replace String    ${locTemplate_link_deatilsField_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_link_deatilsField_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("link_deatilsField_cDetails", _result)
        self._log_step("${status} =    Run Keyword And Return Status    Wait Until Keyword Succeeds     2m    2s    Wait Until Element Is Visible     ${link_deatilsField_cDetails}    ${WAIT}    The value of '${txt_name}' is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${link_deatilsField_cDetails}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self.set_var("status", _result)
        self._log_step("Run Keyword If    not ${status}     Return From Keyword    None")
        self.run_step("Run Keyword If", "not ${status}", "Return From Keyword", "None")
        self._log_step("Scroll To Bottom Of Page")
        self.run_step("Scroll To Bottom Of Page")
        self._log_step("Scroll To Element    ${link_deatilsField_cDetails}")
        self.run_step("Scroll To Element", "${link_deatilsField_cDetails}")
        self._log_step("${txt_value}    Wait Until Keyword Succeeds     2m    2s    Get Text    ${link_deatilsField_cDetails}")
        _result = self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Get Text", "${link_deatilsField_cDetails}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def click_quick_link_by_name_in_details_page(self, txt_link= None):
        '''Click Quick Link By Name In Details Page - MIGRATED\nClick the specific link with given in Related List Quick Links section.\n*Argument:*\n- ${txt_link} - Text of link name.'''
        self._log_keyword_start("Click Quick Link By Name In Details Page")
        self.set_var("txt_link", txt_link)
        if str(txt_link).strip().lower() == "contacts":
            current_url = str(self.page.url)
            if "/lightning/r/Account/" in current_url:
                url_prefix = current_url.split("/lightning/", 1)[0]
                account_id = current_url.split("/lightning/r/Account/", 1)[1].split("/", 1)[0]
                contacts_url = f"{url_prefix}/lightning/r/Account/{account_id}/related/Contacts/view"
                self.page.goto(contacts_url, wait_until="domcontentloaded")
                return None
        self._log_step("Scroll To Bottom Of Page")
        self.run_step("Scroll To Bottom Of Page")
        self._log_step("Scroll To Top Of Page")
        self.run_step("Scroll To Top Of Page")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("${link_quickLink_cDetails}    Replace String    ${locTemplate_link_quickLink_cDetails}    __LINK__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_link_quickLink_cDetails}", "__LINK__", "${txt_link}")
        self.set_var("link_quickLink_cDetails", _result)
        self._log_step("Run Keyword And Continue On Failure    Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${link_quickLink_cDetails}    ${WAIT}    The link '${txt_link}' is not visible.")
        self.run_step("Run Keyword And Continue On Failure", "Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${link_quickLink_cDetails}", "${WAIT}", "The link '${txt_link}' is not visible.")
        self._log_step("Scroll To Element    ${link_quickLink_cDetails}   false")
        self.run_step("Scroll To Element", "${link_quickLink_cDetails}", "false")
        self._log_step("${isClick}    Run Keyword And Return Status    Click Element    ${link_quickLink_cDetails}")
        _result = self.run_step("Run Keyword And Return Status", "Click Element", "${link_quickLink_cDetails}")
        self.set_var("isClick", _result)
        self._log_step("Run Keyword Unless    ${isClick}    Click Element Using Javascript    ${link_quickLink_cDetails}")
        self.run_step("Run Keyword Unless", "${isClick}", "Click Element Using Javascript", "${link_quickLink_cDetails}")
        self._log_step("Sleep    1s")
        self.run_step("Sleep", "1s")
        return None

    def confirm_specific_quick_link_popup_by_name_is_displayed_in_details_page(self, txt_name= None):
        '''Confirm Specific Quick Link Popup By Name Is Displayed In Details Page - MIGRATED\nVerify whether the popup with given is displayed in details page or not.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Quick Link Popup By Name Is Displayed In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_quickPopup_cDetails}    Replace String    ${locTemplate_block_quickPopup_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_quickPopup_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_quickPopup_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${block_quickPopup_cDetails}    ${WAIT}    The '${txt_name}' popup is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_quickPopup_cDetails}", "${WAIT}", "The '${txt_name}' popup is not visible.")
        return None

    def get_table_value_list_of_quick_popup_in_details_page(self):
        '''Get Table Value List Of Quick Popup In Details Page - MIGRATED\nGet the values in the table of quick link's popup in details page.\n*Returns:*\n- ${valueList} - The values in the table.'''
        self._log_keyword_start("Get Table Value List Of Quick Popup In Details Page")
        self._log_step("Wait Until Element Is Visible     ${loc_block_tableValue_cDetails}    ${WAIT}    The table in popup is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_tableValue_cDetails}", "${WAIT}", "The table in popup is not visible.")
        self._log_step("${count}    Get Element Count    ${loc_block_tableValue_cDetails}")
        _result = self.run_step("Get Element Count", "${loc_block_tableValue_cDetails}")
        self.set_var("count", _result)
        self._log_step("${valueList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("valueList", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_tableValues}    Get Text    ${loc_block_tableValue_cDetails}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_block_tableValue_cDetails}\\[${index}]")
        self.set_var("txt_tableValues", _result)
        self._log_step("Append To List    ${valueList}    ${txt_tableValues}")
        self.run_step("Append To List", "${valueList}", "${txt_tableValues}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${valueList}")
        self.run_step("Return From Keyword", "${valueList}")
        return None

    def is_hover_panel_of_related_link_displayed_in_details_page(self):
        '''Is Hover Panel Of Related Link Displayed In Details Page - MIGRATED\nReturns a boolean indicating whether the hover panel for related links is displayed or not.\n*Returns:*\n- ${isDisplayed} - （Boolean) True if the panel is displayed. False otherwise.'''
        self._log_keyword_start("Is Hover Panel Of Related Link Displayed In Details Page")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_block_hoverPanel_cDetails}    ${WAIT}    The hover panel for related links is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_block_hoverPanel_cDetails}", "${WAIT}", "The hover panel for related links is not visible.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword    ${isDisplayed}")
        self.run_step("Return From Keyword", "${isDisplayed}")
        return None

    def click_button_by_name_in_hover_panel_in_details_page(self, txt_button= None):
        '''Click Button By Name In Hover Panel In Details Page - MIGRATED\nClicks on the button by given name in hover panel.\n*Argument(s):*\n- ${txt_button} - Text of button name.'''
        self._log_keyword_start("Click Button By Name In Hover Panel In Details Page")
        self.set_var("txt_button", txt_button)
        self._log_step("${loc_btn_buttonInHoverPanel}    Replace String    ${locTemplate_btn_buttonInHoverPanel_cDetails}    __BTN__    ${txt_button}")
        _result = self.run_step("Replace String", "${locTemplate_btn_buttonInHoverPanel_cDetails}", "__BTN__", "${txt_button}")
        self.set_var("loc_btn_buttonInHoverPanel", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_buttonInHoverPanel}     ${WAIT}    The '${txt_button}' button is not displayed in hover panel.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_buttonInHoverPanel}", "${WAIT}", "The '${txt_button}' button is not displayed in hover panel.")
        self._log_step("Click Element    ${loc_btn_buttonInHoverPanel}")
        self.run_step("Click Element", "${loc_btn_buttonInHoverPanel}")
        return None

    def confirm_show_all_link_displayed_in_details_page(self):
        '''Confirm Show All Link Displayed In Details Page - MIGRATED\nConfirm Show All link in Related List Quick Links section.'''
        self._log_keyword_start("Confirm Show All Link Displayed In Details Page")
        self._log_step("Wait Until Element Is Visible     ${loc_link_showAll_cDetails}    40s    The Show All link is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_showAll_cDetails}", "40s", "The Show All link is not visible.")
        return None

    def click_show_all_link_in_details_page(self):
        '''Click Show All Link In Details Page - MIGRATED\nClick Show All link in Related List Quick Links section.'''
        self._log_keyword_start("Click Show All Link In Details Page")
        self._log_step("Scroll To Top Of Page")
        self.run_step("Scroll To Top Of Page")
        self._log_step("FOR    ${i}    IN RANGE    1    4")
        self.run_step("FOR", "${i}", "IN RANGE", "1", "4")
        self._log_step("Close Hover Panel On Details Page")
        self.run_step("Close Hover Panel On Details Page")
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_link_showAll_cDetails}    40s    The Show All link is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_link_showAll_cDetails}", "40s", "The Show All link is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Run Keyword If    ${isVisible}    Click Element    ${loc_link_showAll_cDetails}")
        self.run_step("Run Keyword If", "${isVisible}", "Click Element", "${loc_link_showAll_cDetails}")
        self._log_step("${isShowLessVisible}    Run Keyword And Return Status    Confirm Specific Show Link Is Visible In Details Page    Show Less")
        _result = self.run_step("Run Keyword And Return Status", "Confirm Specific Show Link Is Visible In Details Page", "Show Less")
        self.set_var("isShowLessVisible", _result)
        self._log_step("Exit For Loop If    ${isShowLessVisible}")
        self.run_step("Exit For Loop If", "${isShowLessVisible}")
        self._log_step("${isDisplayed}    Is Hover Panel Of Related Link Displayed In Details Page")
        _result = self.run_step("Is Hover Panel Of Related Link Displayed In Details Page")
        self.set_var("isDisplayed", _result)
        self._log_step("Run Keyword If    ${isDisplayed}    Click Button By Name In Hover Panel In Details Page    Close")
        self.run_step("Run Keyword If", "${isDisplayed}", "Click Button By Name In Hover Panel In Details Page", "Close")
        self._log_step("END")
        self.run_step("END")
        return None

    def confirm_specific_show_link_is_visible_in_details_page(self, link= None):
        '''Confirm Specific Show Link Is Visible In Details Page - MIGRATED\nVerify the show more/show less link is visible or not.\n*Argument(s):*\n- ${link} - The name of the link at the footer of the Quick Link section.'''
        self._log_keyword_start("Confirm Specific Show Link Is Visible In Details Page")
        self.set_var("link", link)
        self._log_step("${loc_link_expandQuickLink}    Replace String    ${locTemplate_link_expandQuickLink_cDetails}    __LINK__    ${link}")
        _result = self.run_step("Replace String", "${locTemplate_link_expandQuickLink_cDetails}", "__LINK__", "${link}")
        self.set_var("loc_link_expandQuickLink", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_link_expandQuickLink}    ${WAIT}    The '${link}' link is not visible in Details page.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_expandQuickLink}", "${WAIT}", "The '${link}' link is not visible in Details page.")
        return None

    def get_info_message_displayed_in_details_page(self):
        '''Get Info Message Displayed In Details Page - MIGRATED\nReturns the text of info message displayed on detail page.\n*Returns:*\n- ${txt_infoMessage} - The text of info message.'''
        self._log_keyword_start("Get Info Message Displayed In Details Page")
        self._log_step("# The 'Capture Page Screenshot' is for track can't get info msg problem #")
        self._log_step("Wait Until Keyword Succeeds    1m    1s    Wait Until Element Is Visible    ${loc_block_infoMessage_cDetails}     ${WAIT}     The info message is not visible on detail page.")
        self.run_step("Wait Until Keyword Succeeds", "1m", "1s", "Wait Until Element Is Visible", "${loc_block_infoMessage_cDetails}", "${WAIT}", "The info message is not visible on detail page.")
        self._log_step("${txt_infoMessage}    Get Text    ${loc_block_infoMessage_cDetails}")
        _result = self.run_step("Get Text", "${loc_block_infoMessage_cDetails}")
        self.set_var("txt_infoMessage", _result)
        self._log_step("Capture Page Screenshot    test2.png")
        self.run_step("Capture Page Screenshot", "test2.png")
        self._log_step("Return From Keyword    ${txt_infoMessage}")
        self.run_step("Return From Keyword", "${txt_infoMessage}")
        return None

    def get_account_text_at_head_section_in_details_page(self):
        '''Get Account Text At Head Section In Details Page - MIGRATED\nGet the text of account at head section in details page.\n*Returns:*\n- ${txt_acct} - Text of account.'''
        self._log_keyword_start("Get Account Text At Head Section In Details Page")
        self._log_step("Wait Until Element Is Visible     ${loc_block_accountTxt_cDetails}    ${WAIT}    The account text section is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_accountTxt_cDetails}", "${WAIT}", "The account text section is not visible.")
        self._log_step("${txt_acct}    Get Text    ${loc_block_accountTxt_cDetails}")
        _result = self.run_step("Get Text", "${loc_block_accountTxt_cDetails}")
        self.set_var("txt_acct", _result)
        self._log_step("Return From Keyword    ${txt_acct}")
        self.run_step("Return From Keyword", "${txt_acct}")
        return None

    def confirm_specific_head_field_by_name_is_displayed_in_details_page(self, txt_name= None):
        '''Confirm Specific Head Field By Name Is Displayed In Details Page - MIGRATED\nVerify whether the head field with given is displayed in details page or not.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Head Field By Name Is Displayed In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_headFields_cDetails}    Replace String    ${locTemplate_block_headFields_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_headFields_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_headFields_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${block_headFields_cDetails}    ${WAIT}    The '${txt_name}' head field is not visible.")
        self.run_step("Wait Until Element Is Visible", "${block_headFields_cDetails}", "${WAIT}", "The '${txt_name}' head field is not visible.")
        return None

    def click_head_link_by_name_in_details_page(self, txt_link= None):
        '''Click Head Link By Name In Details Page - MIGRATED\nClick the head link with given in details page.\n*Argument:*\n- ${txt_link} - Text of field name.'''
        self._log_keyword_start("Click Head Link By Name In Details Page")
        self.set_var("txt_link", txt_link)
        self._log_step("${link_headFields_cDetails}    Replace String    ${locTemplate_link_headFields_cDetails}    __NAME__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_link_headFields_cDetails}", "__NAME__", "${txt_link}")
        self.set_var("link_headFields_cDetails", _result)
        self._log_step("Scroll To Top Of Page")
        self.run_step("Scroll To Top Of Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${link_headFields_cDetails}    ${WAIT}    The link '${txt_link}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${link_headFields_cDetails}", "${WAIT}", "The link '${txt_link}' is not visible.")
        self._log_step("Click Element Using Javascript    ${link_headFields_cDetails}")
        self.run_step("Click Element Using Javascript", "${link_headFields_cDetails}")
        return None

    def get_head_field_value_by_name_in_details_page(self, txt_link= None):
        '''Get Head Field Value By Name In Details Page - MIGRATED\nGet the head link value with given in details page.\n*Argument:*\n- ${txt_link} - Text of field name.\n*Returns:*\n- ${txt_value} - Text of field value.'''
        self._log_keyword_start("Get Head Field Value By Name In Details Page")
        self.set_var("txt_link", txt_link)
        self._log_step("${link_headFields_cDetails}    Replace String    ${locTemplate_link_headFields_cDetails}    __NAME__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_link_headFields_cDetails}", "__NAME__", "${txt_link}")
        self.set_var("link_headFields_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    5m    1s    Page Should Contain Element     ${link_headFields_cDetails}   The link '${txt_link}' is not loaded on page.")
        self.run_step("Wait Until Keyword Succeeds", "5m", "1s", "Page Should Contain Element", "${link_headFields_cDetails}", "The link '${txt_link}' is not loaded on page.")
        self._log_step("Scroll To Element    ${link_headFields_cDetails}   false")
        self.run_step("Scroll To Element", "${link_headFields_cDetails}", "false")
        self._log_step("Scroll To Top Of Page")
        self.run_step("Scroll To Top Of Page")
        self._log_step("Sleep   2s")
        self.run_step("Sleep", "2s")
        self._log_step("Wait Until Element Is Visible     ${link_headFields_cDetails}    ${WAIT}    The link '${txt_link}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_headFields_cDetails}", "${WAIT}", "The link '${txt_link}' is not visible.")
        self._log_step("${txt_value}    Get Text    ${link_headFields_cDetails}")
        _result = self.run_step("Get Text", "${link_headFields_cDetails}")
        self.set_var("txt_value", _result)
        self._log_step("Return From Keyword    ${txt_value}")
        self.run_step("Return From Keyword", "${txt_value}")
        return None

    def get_title_text_on_converted_popup_in_details_page(self):
        '''Get Title Text On Converted Popup In Details Page - MIGRATED\nGet the block title text on converted popup in details page.\n*Returns:*\n- ${titleList} - Title list.'''
        self._log_keyword_start("Get Title Text On Converted Popup In Details Page")
        self._log_step("Wait Until Element Is Visible     ${loc_txt_blockTitle_cDetails}    ${WAIT}    The title on the converted popup is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_txt_blockTitle_cDetails}", "${WAIT}", "The title on the converted popup is not visible.")
        self._log_step("${count}    Get Element Count    ${loc_txt_blockTitle_cDetails}")
        _result = self.run_step("Get Element Count", "${loc_txt_blockTitle_cDetails}")
        self.set_var("count", _result)
        self._log_step("${titleList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("titleList", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt}    Get Text    ${loc_txt_blockTitle_cDetails}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_txt_blockTitle_cDetails}\\[${index}]")
        self.set_var("txt", _result)
        self._log_step("Append To List    ${titleList}     ${txt}")
        self.run_step("Append To List", "${titleList}", "${txt}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${titleList}")
        self.run_step("Return From Keyword", "${titleList}")
        return None

    def get_quick_link_full_text_by_name_in_details_page(self, txt_link= None):
        '''Get Quick Link Full Text By Name In Details Page - MIGRATED\nGet the specific link text with given in Related List Quick Links section.\n*Argument:*\n- ${txt_link} - Text of link name.\n*Returns:*\n- ${fullTxt} - The full text of quick link.'''
        self._log_keyword_start("Get Quick Link Full Text By Name In Details Page")
        self.set_var("txt_link", txt_link)
        self._log_step("${link_quickLink_cDetails}    Replace String    ${locTemplate_linkTxt_quickLink_cDetails}    __LINK__    ${txt_link}")
        _result = self.run_step("Replace String", "${locTemplate_linkTxt_quickLink_cDetails}", "__LINK__", "${txt_link}")
        self.set_var("link_quickLink_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${link_quickLink_cDetails}    40s    The link '${txt_link}' is not visible.")
        self.run_step("Wait Until Element Is Visible", "${link_quickLink_cDetails}", "40s", "The link '${txt_link}' is not visible.")
        self._log_step("${fullTxt}    Get Text    ${link_quickLink_cDetails}")
        _result = self.run_step("Get Text", "${link_quickLink_cDetails}")
        self.set_var("fullTxt", _result)
        self._log_step("Return From Keyword    ${fullTxt}")
        self.run_step("Return From Keyword", "${fullTxt}")
        return None

    def confirm_info_message_is_not_displayed_in_details_page(self):
        '''Confirm Info Message Is Not Displayed In Details Page - MIGRATED\nVerify whether the info message is displayed or not.'''
        self._log_keyword_start("Confirm Info Message Is Not Displayed In Details Page")
        self._log_step("Wait Until Keyword Succeeds    2m    1s     Wait Until Element Is Not Visible    ${loc_block_infoMessage_cDetails}     ${WAIT}     The info message is still visible on detail page.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "1s", "Wait Until Element Is Not Visible", "${loc_block_infoMessage_cDetails}", "${WAIT}", "The info message is still visible on detail page.")
        return None

    def click_related_to_link_by_id_in_details_page(self, id_relatedto= None):
        '''Click Related To Link By Id In Details Page - MIGRATED\nClick related to link by id in details page.\n*Arguments:*\n- ${id_relatedTo} - The id of related to link.'''
        self._log_keyword_start("Click Related To Link By Id In Details Page")
        self.set_var("id_relatedto", id_relatedto)
        self._log_step("${link_relatedTo_cDetails}    Replace String    ${locTemplate_link_relatedTo_cDetails}    __NUMBER__    ${id_relatedTo}")
        _result = self.run_step("Replace String", "${locTemplate_link_relatedTo_cDetails}", "__NUMBER__", "${id_relatedTo}")
        self.set_var("link_relatedTo_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    2min    2s    Wait Until Element Is Visible     ${link_relatedTo_cDetails}    ${WAIT}    The '${id_relatedTo}' Related To link is not visible on detail page.")
        self.run_step("Wait Until Keyword Succeeds", "2min", "2s", "Wait Until Element Is Visible", "${link_relatedTo_cDetails}", "${WAIT}", "The '${id_relatedTo}' Related To link is not visible on detail page.")
        self._log_step("Click Element Using Javascript    ${link_relatedTo_cDetails}")
        self.run_step("Click Element Using Javascript", "${link_relatedTo_cDetails}")
        return None

    def is_specific_button_by_name_displayed_at_right_top_of_details_page(self, txt_name= None):
        '''Is Specific Button By Name Displayed At Right Top Of Details Page - MIGRATED\nReturn a boolean indicating whether the specific button by name is displayed at the right top of details page.\n*Argument:*\n- ${txt_name} - Text of button name like View Account Hierarchy/Edit/New Note/Clone/New Opportunity/Convert/Delete.\n*Returns:*\n- ${isVisible} - (Boolean) True if the specific button is displayed at the right top of details page. False otherwise.'''
        self._log_keyword_start("Is Specific Button By Name Displayed At Right Top Of Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Close All Event Notifications")
        self.run_step("Close All Event Notifications")
        self._log_step("${btn_actionBtns_cDetails}    Replace String    ${locTemplate_btn_actionBtns_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_actionBtns_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("btn_actionBtns_cDetails", _result)
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Keyword Succeeds    3mins    2s    Page Should Contain Element     ${btn_actionBtns_cDetails}")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Keyword Succeeds", "3mins", "2s", "Page Should Contain Element", "${btn_actionBtns_cDetails}")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword    ${isVisible}")
        self.run_step("Return From Keyword", "${isVisible}")
        return None

    def click_specific_button_by_name_at_right_top_of_details_page(self, txt_name= None):
        '''Click Specific Button By Name At Right Top Of Details Page - MIGRATED\nClick specific button by name at the right top of details page.\n*Argument:*\n- ${txt_name} - Text of button name like View Account Hierarchy/Edit/New Note/Clone/New Opportunity/Convert/Delete.'''
        self._log_keyword_start("Click Specific Button By Name At Right Top Of Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("Close All Event Notifications")
        self.run_step("Close All Event Notifications")
        self._log_step("${btn_actionBtns_cDetails}    Replace String    ${locTemplate_btn_actionBtns_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_actionBtns_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("btn_actionBtns_cDetails", _result)
        self._log_step("${isVisible}    Wait Until Keyword Succeeds    2mins    2s    Run Keyword And Return Status    Page Should Contain Element     ${btn_actionBtns_cDetails}")
        _result = self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Run Keyword And Return Status", "Page Should Contain Element", "${btn_actionBtns_cDetails}")
        self.set_var("isVisible", _result)
        if not bool(_result):
            # Hidden actions path (Lightning): use Show More actions then choose the option.
            try:
                self._log_step("Click Show More Action Button In Details Page")
                self.run_step("Click Show More Action Button In Details Page")
            except Exception:
                # Fallback selector provided by user flow.
                more_btn = self.page.locator(
                    "xpath=(//button[.//span[contains(normalize-space(.),'Show more actions')] or .//*[local-name()='svg' and @data-key='down']])[1]"
                ).first
                more_btn.wait_for(state="visible", timeout=10000)
                more_btn.click(force=True, timeout=5000)
            self._log_step("Click Option By Name In Recent List Views Dropdown In Details Page    ${txt_name}")
            self.run_step("Click Option By Name In Recent List Views Dropdown In Details Page", "${txt_name}")
            return None

        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Page Should Contain Element     ${btn_actionBtns_cDetails}")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Page Should Contain Element", "${btn_actionBtns_cDetails}")
        self._log_step("Scroll To Element    ${btn_actionBtns_cDetails}    false")
        self.run_step("Scroll To Element", "${btn_actionBtns_cDetails}", "false")
        self._log_step("Click Element    ${btn_actionBtns_cDetails}")
        self.run_step("Click Element", "${btn_actionBtns_cDetails}")
        return None

    def click_option_by_name_in_recent_list_views_dropdown_in_details_page(self, txt_name= None):
        '''Click Option By Name In Recent List Views Dropdown In Details Page - MIGRATED\nClick the specific option in dropdown menu of Details Page.\n*Argument:*\n- ${txt_name} - Text of the specific text in dropdown menu.'''
        self._log_keyword_start("Click Option By Name In Recent List Views Dropdown In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_optionInDropdownMenu_cDetails}    Replace String    ${locTemplate_block_optionInDropdownMenu_cDetails}    __TEXT__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_optionInDropdownMenu_cDetails}", "__TEXT__", "${txt_name}")
        self.set_var("block_optionInDropdownMenu_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${block_optionInDropdownMenu_cDetails}     40s    The specific option with the text '${txt_name}' of dropdown menu is not visible in Details Page.")
        self.run_step("Wait Until Element Is Visible", "${block_optionInDropdownMenu_cDetails}", "40s", "The specific option with the text '${txt_name}' of dropdown menu is not visible in Details Page.")
        self._log_step("Click Element Using Javascript   ${block_optionInDropdownMenu_cDetails}")
        self.run_step("Click Element Using Javascript", "${block_optionInDropdownMenu_cDetails}")
        return None

    def click_specific_tab_name_in_details_page(self, tabname= None):
        '''Click Specific Tab Name In Details Page - MIGRATED\nClicks the specific tab name in detail page.\n*Arguments:*\n- ${tabName} - Tab name, relatedLists or detail.'''
        self._log_keyword_start("Click Specific Tab Name In Details Page")
        self.set_var("tabname", tabname)
        self.set_var("tabName", tabname)
        tab_label = str(tabname) if tabname is not None else ""
        template = str(self._variables.get("locTemplate_btn_tab_cDetails", ""))
        _result = template.replace("__NAME__", tab_label)
        self.set_var("loc_btn_tab_cDetails", _result)
        active_selector = (
            "xpath=(//div[contains(@class,'oneContent active')]"
            f"//li[contains(@class,'active') and (@data-label='{tab_label}' or .//a[@data-tab-value='{tab_label}Tab'] or .//a[@data-tab-name='{tab_label}Tab'])])[1]"
        )
        try:
            if self.page.locator(active_selector).count() > 0:
                self.logger.info("[TAB-SKIP] tab=%s already active", tab_label)
                return None
        except Exception:
            pass
        self._log_step("Wait Until Keyword Succeeds    2mins    2s    Wait Until Element Is Visible     ${loc_btn_tab_cDetails}    ${WAIT}    The tab is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2mins", "2s", "Wait Until Element Is Visible", "${loc_btn_tab_cDetails}", "${WAIT}", "The tab is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_btn_tab_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_btn_tab_cDetails}")
        return None

    def confirm_specific_tab_is_displayed_in_details_page(self, tabname= None):
        '''Confirm Specific Tab Is Displayed In Details Page - MIGRATED\nChecks if the specific tab is displayed in detail page.\n*Arguments:*\n- ${tabName} - Tab name, relatedLists or detail.'''
        self._log_keyword_start("Confirm Specific Tab Is Displayed In Details Page")
        self.set_var("tabname", tabname)
        self._log_step("${loc_btn_activeTab_cDetails}    Replace String    ${locTemplate_btn_activeTab_cDetails}    __NAME__    ${tabName}")
        _result = self.run_step("Replace String", "${locTemplate_btn_activeTab_cDetails}", "__NAME__", "${tabName}")
        self.set_var("loc_btn_activeTab_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${loc_btn_activeTab_cDetails}    ${WAIT}    The '${tabName}' tab is not displayed as active.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_activeTab_cDetails}", "${WAIT}", "The '${tabName}' tab is not displayed as active.")
        return None

    def click_show_more_action_button_in_details_page(self):
        '''Click Show More Action Button In Details Page - MIGRATED\nClick show more action button at right corner in details page.'''
        self._log_keyword_start("Click Show More Action Button In Details Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_button_showMoreActions_cDetails}    10s    The show more action button is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_button_showMoreActions_cDetails}", "10s", "The show more action button is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_button_showMoreActions_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_button_showMoreActions_cDetails}")
        return None

    def get_address_text_in_details_page(self):
        '''Get Address Text In Details Page - MIGRATED\nGet the text of address in details page.\n*Returns:*\n- ${txt_address} - The text of address.'''
        self._log_keyword_start("Get Address Text In Details Page")
        self._log_step("Wait Until Keyword Succeeds    ${WAIT}    1s    Page Should Contain Element     ${loc_block_address_cDetails}    ${WAIT}    The address is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "${WAIT}", "1s", "Page Should Contain Element", "${loc_block_address_cDetails}", "${WAIT}", "The address is not visible.")
        self._log_step("Scroll To Element    ${loc_block_address_cDetails}")
        self.run_step("Scroll To Element", "${loc_block_address_cDetails}")
        self._log_step("${txt_address}    Get Text    ${loc_block_address_cDetails}")
        _result = self.run_step("Get Text", "${loc_block_address_cDetails}")
        self.set_var("txt_address", _result)
        self._log_step("Return From Keyword    ${txt_address}")
        self.run_step("Return From Keyword", "${txt_address}")
        return None

    def is_specific_section_expanded_in_details_page(self, txt_section= None):
        '''Is Specific Section Expanded In Details Page - MIGRATED\nReturns a boolean indicating whether the specific section is expanded or not in details page.\n*Arguments:*\n- ${txt_section} - The text of section name.\n*Returns:*\n- ${isExpanded} - (Boolean) True if the specific section expanded, false otherwise.'''
        self._log_keyword_start("Is Specific Section Expanded In Details Page")
        self.set_var("txt_section", txt_section)
        self._log_step("${loc_btn_sectionExpand}    Replace String    ${locTemplate_btn_sectionExpand_cDetails}    __NAME__    ${txt_section}")
        _result = self.run_step("Replace String", "${locTemplate_btn_sectionExpand_cDetails}", "__NAME__", "${txt_section}")
        self.set_var("loc_btn_sectionExpand", _result)
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Wait Until Element Is Visible    ${loc_btn_sectionExpand}    30s    The expand button is not visible in details page.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_btn_sectionExpand}", "30s", "The expand button is not visible in details page.")
        self.set_var("isDisplayed", _result)
        self._log_step("Return From Keyword If    not ${isDisplayed}    ${FALSE}")
        self.run_step("Return From Keyword If", "not ${isDisplayed}", "${FALSE}")
        self._log_step("${bool}    Get Element Attribute    ${loc_btn_sectionExpand}    aria-expanded")
        _result = self.run_step("Get Element Attribute", "${loc_btn_sectionExpand}", "aria-expanded")
        self.set_var("bool", _result)
        self._log_step("${isExpanded}    Set Variable If    '${bool}'=='true'    ${TRUE}    ${FALSE}")
        _result = self.run_step("Set Variable If", "'${bool}'=='true'", "${TRUE}", "${FALSE}")
        self.set_var("isExpanded", _result)
        self._log_step("Return From Keyword    ${isExpanded}")
        self.run_step("Return From Keyword", "${isExpanded}")
        return None

    def click_specific_section_expanded_button_in_details_page(self, txt_section= None):
        '''Click Specific Section Expanded Button In Details Page - MIGRATED\nClicks the specific section expanded button in details page.\n*Arguments:*\n- ${txt_section} - The text of section name.'''
        self._log_keyword_start("Click Specific Section Expanded Button In Details Page")
        self.set_var("txt_section", txt_section)
        self._log_step("${loc_btn_sectionExpand}    Replace String    ${locTemplate_btn_sectionExpand_cDetails}    __NAME__    ${txt_section}")
        _result = self.run_step("Replace String", "${locTemplate_btn_sectionExpand_cDetails}", "__NAME__", "${txt_section}")
        self.set_var("loc_btn_sectionExpand", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_btn_sectionExpand}    ${WAIT}    The expand button is not visible in details page.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_sectionExpand}", "${WAIT}", "The expand button is not visible in details page.")
        self._log_step("Click Element    ${loc_btn_sectionExpand}")
        self.run_step("Click Element", "${loc_btn_sectionExpand}")
        return None

    def confirm_field_values_on_details_section_in_details_page(self, accountname= None, ordername= None, servicetier= None, contactname= None, tablevaluelist= None):
        '''Confirm Field Values On Details Section In Details Page - MIGRATED\nChecks the field values match the values on notes/excel sheet.\n*Arguments:*\n- ${accountName}- Account name created in batch 01.\n- ${orderName}- Order name created in batch 01.\n- ${serviceTier}- Server Tier in account page.\n- ${contactName}- Contact name created in batch 01.'''
        self._log_keyword_start("Confirm Field Values On Details Section In Details Page")
        self.set_var("accountname", accountname)
        self.set_var("ordername", ordername)
        self.set_var("servicetier", servicetier)
        self.set_var("contactname", contactname)
        self.set_var("tablevaluelist", tablevaluelist)
        self._log_step("${openDateTimeString}=    Get Field Value By Name On Details Page   Date/Time Opened")
        _result = self.run_step("Get Field Value By Name On Details Page", "Date/Time Opened")
        self.set_var("openDateTimeString", _result)
        self._log_step("${openDateString}    Remove String Using Regexp    ${openDateTimeString}    ,.*")
        _result = self.run_step("Remove String Using Regexp", "${openDateTimeString}", ",.*")
        self.set_var("openDateString", _result)
        self._log_step("${openDate}=    Convert Date    ${openDateString}    date_format=%m/%d/%Y")
        _result = self.run_step("Convert Date", "${openDateString}", "date_format=%m/%d/%Y")
        self.set_var("openDate", _result)
        self._log_step("${taskDueDays}=    Run Keyword If    '${tableValueList}[5]'!=''    Convert To Integer     ${tableValueList}[5]")
        _result = self.run_step("Run Keyword If", "'${tableValueList}[5]'!=''", "Convert To Integer", "${tableValueList}[5]")
        self.set_var("taskDueDays", _result)
        self._log_step("${platform}=    Evaluate    sys.platform    sys")
        _result = self.run_step("Evaluate", "sys.platform", "sys")
        self.set_var("platform", _result)
        self._log_step("${resultFormatString}=    Set Variable If    '${platform}'=='win32'    %#m/%#d/%Y    %-m/%-d/%Y")
        _result = self.run_step("Set Variable If", "'${platform}'=='win32'", "%#m/%#d/%Y", "%-m/%-d/%Y")
        self.set_var("resultFormatString", _result)
        self._log_step("${caseDueDate}=    Run Keyword If    '${tableValueList}[5]'!=''    Add Time To Date    ${openDate}    ${taskDueDays} days    result_format=${resultFormatString}    ELSE Set Variable None")
        _result = self.run_step("Run Keyword If", "'${tableValueList}[5]'!=''", "Add Time To Date", "${openDate}", "${taskDueDays} days", "result_format=${resultFormatString}", "ELSE Set Variable None")
        self.set_var("caseDueDate", _result)
        self._log_step("${caseDueDate}=    Set Variable If    '${tableValueList}[0]'=='Quality Assurance Checklist'    None    ${caseDueDate}")
        _result = self.run_step("Set Variable If", "'${tableValueList}[0]'=='Quality Assurance Checklist'", "None", "${caseDueDate}")
        self.set_var("caseDueDate", _result)
        self._log_step("${verifyDict}    Create Dictionary    Account Name=${accountName}    Order Name=${orderName}    Case Origin=Provisioning    Case Owner=${tableValueList}[1] Case Category=${tableValueList}[2] Case Sub-Category=${tableValueList}[3] Case Type=${tableValueList}[4]    Service Tier=${serviceTier} Contact Name=${contactName} Status=New Subject=${tableValueList}[0] Case Due Date=${caseDueDate}")
        _result = self.run_step("Create Dictionary", "Account Name=${accountName}", "Order Name=${orderName}", "Case Origin=Provisioning", "Case Owner=${tableValueList}[1] Case Category=${tableValueList}[2] Case Sub-Category=${tableValueList}[3] Case Type=${tableValueList}[4]", "Service Tier=${serviceTier} Contact Name=${contactName} Status=New Subject=${tableValueList}[0] Case Due Date=${caseDueDate}")
        self.set_var("verifyDict", _result)
        self._log_step("FOR    ${fieldName}    ${expectValue}    IN ZIP    ${verifyDict.keys()}    ${verifyDict.values()}")
        self.run_step("FOR", "${fieldName}", "${expectValue}", "IN ZIP", "${verifyDict.keys()}", "${verifyDict.values()}")
        self._log_step("${actualValue}=    Get Field Value By Name On Details Page    ${fieldName}")
        _result = self.run_step("Get Field Value By Name On Details Page", "${fieldName}")
        self.set_var("actualValue", _result)
        self._log_step("#There are bugs for \"Targeted Ads Service\" and \"Case Owner\", and the case will pass when the bug be fixed.")
        self._log_step("Run Keyword And Continue On Failure    Should Contain    ${actualValue}     ${expectValue}    The field value is not match the value on notes/excel sheet, existing bug for \"Case Owner\" and \"Targeted Ads Service\" about BOND-18036 and BOND-18038.")
        self.run_step("Run Keyword And Continue On Failure", "Should Contain", "${actualValue}", "${expectValue}", "The field value is not match the value on notes/excel sheet, existing bug for \"Case Owner\" and \"Targeted Ads Service\" about BOND-18036 and BOND-18038.")
        self._log_step("END")
        self.run_step("END")
        return None

    def confirm_specific_value_is_blank_by_name_on_details_page(self, txt_name= None):
        '''Confirm Specific Value Is Blank By Name On Details Page - MIGRATED\nConfirm specific value is blank.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Value Is Blank By Name On Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${txt_deatilsField_cDetails}    Replace String    ${locTemplate_txt_deatilsField_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_txt_deatilsField_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("txt_deatilsField_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds     30s    1s    Page Should Contain Element     ${txt_deatilsField_cDetails}   The value of '${txt_name}' is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "30s", "1s", "Page Should Contain Element", "${txt_deatilsField_cDetails}", "The value of '${txt_name}' is not visible.")
        self._log_step("Scroll Through Page")
        self.run_step("Scroll Through Page")
        self._log_step("Scroll To Element    ${txt_deatilsField_cDetails}")
        self.run_step("Scroll To Element", "${txt_deatilsField_cDetails}")
        self._log_step("${txt_value}    Get Text    ${txt_deatilsField_cDetails}")
        _result = self.run_step("Get Text", "${txt_deatilsField_cDetails}")
        self.set_var("txt_value", _result)
        self._log_step("Should Be Empty    ${txt_value}")
        self.run_step("Should Be Empty", "${txt_value}")
        return None

    def confirm_specific_checkbox_is_selected_by_name_on_details_page(self, txt_name= None):
        '''Confirm Specific Checkbox Is Selected By Name On Details Page - MIGRATED\nConfirm specific checkbox is selected.\n*Argument:*\n- ${txt_name} - Text of field name.'''
        self._log_keyword_start("Confirm Specific Checkbox Is Selected By Name On Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${txt_specificCheckbox_cDetails}    Replace String    ${locTemplate_checkBox_specificField_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_checkBox_specificField_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("txt_specificCheckbox_cDetails", _result)
        self._log_step("Page Should Contain Element     ${txt_specificCheckbox_cDetails}    ${WAIT}    The value of '${txt_name}' is not visible.")
        self.run_step("Page Should Contain Element", "${txt_specificCheckbox_cDetails}", "${WAIT}", "The value of '${txt_name}' is not visible.")
        self._log_step("Checkbox Should Be Selected     ${txt_specificCheckbox_cDetails}")
        self.run_step("Checkbox Should Be Selected", "${txt_specificCheckbox_cDetails}")
        return None

    def check_specific_field_value_and_update_on_details_page(self, txt_name= None, txt_fieldvalue= None):
        '''Check Specific Field Value And Update On Details Page - MIGRATED\nCheck whether the field shown with value, if has not, then update it with given value.\n*Argument:*\n- ${txt_name} - Text of field name.\n- ${txt_fieldValue} - Text of field value.'''
        self._log_keyword_start("Check Specific Field Value And Update On Details Page")
        self.set_var("txt_name", txt_name)
        self.set_var("txt_fieldvalue", txt_fieldvalue)
        self._log_step("${status}    Run Keyword And Return Status    Confirm Specific Value Is Blank By Name On Details Page   ${txt_name}")
        _result = self.run_step("Run Keyword And Return Status", "Confirm Specific Value Is Blank By Name On Details Page", "${txt_name}")
        self.set_var("status", _result)
        self._log_step("Return From Keyword If    not ${status}")
        self.run_step("Return From Keyword If", "not ${status}")
        self._log_step("Click Specific Field Edit Button On Details Page    ${txt_name}")
        self.run_step("Click Specific Field Edit Button On Details Page", "${txt_name}")
        self._log_step("Click Dropdwon Field By Name On Edit Quote Page    ${txt_name}")
        self.run_step("Click Dropdwon Field By Name On Edit Quote Page", "${txt_name}")
        self._log_step("Select Option By Name On Edit Quote Page    ${txt_fieldValue}")
        self.run_step("Select Option By Name On Edit Quote Page", "${txt_fieldValue}")
        self._log_step("Click Button By Name In New Modal    Save")
        self.run_step("Click Button By Name In New Modal", "Save")
        self._log_step("Sleep    3s    Wait page loaded.")
        self.run_step("Sleep", "3s", "Wait page loaded.")
        return None

    def get_id_from_url_in_details_page(self):
        '''Get Id From Url In Details Page - MIGRATED\nGet the id from page url.\n*Returns:*\n- ${id} - Text of id like Account ID/Contact ID/Quote ID and so on.'''
        self._log_keyword_start("Get Id From Url In Details Page")
        self._log_step("${path}    Get Location")
        _result = self.run_step("Get Location")
        self.set_var("path", _result)
        self._log_step("${pathList}    Split String From Right    ${path}    /    -1")
        _result = self.run_step("Split String From Right", "${path}", "/", "-1")
        self.set_var("pathList", _result)
        self._log_step("${id}    Get From List    ${pathList}    -2")
        _result = self.run_step("Get From List", "${pathList}", "-2")
        self.set_var("id", _result)
        self._log_step("Return From Keyword    ${id}")
        self.run_step("Return From Keyword", "${id}")
        return None

    def click_specific_button_under_specific_section_in_details_page(self, txt_section= None, txt_button= None):
        '''Click Specific Button Under Specific Section In Details Page - MIGRATED\nClick specific button under specific section with given in details page.\n*Argument:*\n- ${txt_section} - Text of section name.\n- ${txt_button} - Text of button name.'''
        self._log_keyword_start("Click Specific Button Under Specific Section In Details Page")
        self.set_var("txt_section", txt_section)
        self.set_var("txt_button", txt_button)
        self._log_step("${btn_sectionButton_cDetails}    Replace String    ${locTemplate_btn_sectionButton_cDetails}    __SECTION__    ${txt_section}")
        _result = self.run_step("Replace String", "${locTemplate_btn_sectionButton_cDetails}", "__SECTION__", "${txt_section}")
        self.set_var("btn_sectionButton_cDetails", _result)
        self._log_step("${btn_sectionButton_cDetails}    Replace String    ${btn_sectionButton_cDetails}    __BUTTON__    ${txt_button}")
        _result = self.run_step("Replace String", "${btn_sectionButton_cDetails}", "__BUTTON__", "${txt_button}")
        self.set_var("btn_sectionButton_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_sectionButton_cDetails}    ${WAIT}    The '${txt_button}' button under '${txt_section}' section is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_sectionButton_cDetails}", "${WAIT}", "The '${txt_button}' button under '${txt_section}' section is not visible.")
        self._log_step("Click Element Using Javascript     ${btn_sectionButton_cDetails}")
        self.run_step("Click Element Using Javascript", "${btn_sectionButton_cDetails}")
        self._log_step("## Related Tab ##")
        return None

    def click_new_button_by_section_name_in_details_page(self, txt_name= None):
        '''Click New Button By Section Name In Details Page - MIGRATED\nClick New button by section name with given in details page.\n*Argument:*\n- ${txt_name} - Text of section name.'''
        self._log_keyword_start("Click New Button By Section Name In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_sectionNew_cDetails}    Replace String    ${locTemplate_btn_sectionNew_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_sectionNew_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("btn_sectionNew_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${btn_sectionNew_cDetails}    ${WAIT}    The New button of '${txt_name}' section is not visible.")
        self.run_step("Wait Until Element Is Visible", "${btn_sectionNew_cDetails}", "${WAIT}", "The New button of '${txt_name}' section is not visible.")
        self._log_step("Click Element Using Javascript     ${btn_sectionNew_cDetails}")
        self.run_step("Click Element Using Javascript", "${btn_sectionNew_cDetails}")
        return None

    def get_row_count_by_section_name_in_details_page(self, txt_name= None):
        '''Get Row Count By Section Name In Details Page - MIGRATED\nGet the row count by section name with given in details page.\n*Argument:*\n- ${txt_name} - Text of section name.\n*Returns:*\n- ${count} - The number of row.'''
        self._log_keyword_start("Get Row Count By Section Name In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${block_sectionRow_cDetails}    Replace String    ${locTemplate_block_sectionRow_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_sectionRow_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("block_sectionRow_cDetails", _result)
        self._log_step("${status}    Run Keyword And Return Status    Wait Until Element Is Visible     ${block_sectionRow_cDetails}    30s    The New button of '${txt_name}' section is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${block_sectionRow_cDetails}", "30s", "The New button of '${txt_name}' section is not visible.")
        self.set_var("status", _result)
        self._log_step("Return From Keyword If    not ${status}    0")
        self.run_step("Return From Keyword If", "not ${status}", "0")
        self._log_step("${count}    Get Element Count    ${block_sectionRow_cDetails}")
        _result = self.run_step("Get Element Count", "${block_sectionRow_cDetails}")
        self.set_var("count", _result)
        self._log_step("Return From Keyword    ${count}")
        self.run_step("Return From Keyword", "${count}")
        return None

    def click_save_button_in_activity_section_in_details_page(self):
        '''Click Save Button In Activity Section In Details Page - MIGRATED\nClicks the Save button in Activity section in details page.'''
        self._log_keyword_start("Click Save Button In Activity Section In Details Page")
        self._log_step("Wait Until Element Is Visible     ${loc_btn_activitySave_cDetails}    ${WAIT}    The Save button of 'Activity' section is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_activitySave_cDetails}", "${WAIT}", "The Save button of 'Activity' section is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_btn_activitySave_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_btn_activitySave_cDetails}")
        return None

    def click_specific_event_by_text_in_details_page(self, txt_event= None):
        '''Click Specific Event By Text In Details Page - MIGRATED\nClicks the specific event link in Activity section in details page.\n*Argument:*\n- ${txt_event} - Text of event name.'''
        self._log_keyword_start("Click Specific Event By Text In Details Page")
        self.set_var("txt_event", txt_event)
        self._log_step("${link_event_cDetails}    Replace String    ${locTemplate_link_event_cDetails}    __TITLE__    ${txt_event}")
        _result = self.run_step("Replace String", "${locTemplate_link_event_cDetails}", "__TITLE__", "${txt_event}")
        self.set_var("link_event_cDetails", _result)
        self._log_step("Wait Until Element Is Visible     ${link_event_cDetails}    ${WAIT}    The '${txt_event}' event link is not visible in Activity section.")
        self.run_step("Wait Until Element Is Visible", "${link_event_cDetails}", "${WAIT}", "The '${txt_event}' event link is not visible in Activity section.")
        self._log_step("Click Element Using Javascript    ${link_event_cDetails}")
        self.run_step("Click Element Using Javascript", "${link_event_cDetails}")
        return None

    def get_active_item_header_in_details_page(self):
        '''Get Active Item Header In Details Page - MIGRATED\nReturns the text of active tab header in Activity section in details page..\n*Returns:*\n- ${txt_itemHeader} - Text of active tab header in Activity section.'''
        self._log_keyword_start("Get Active Item Header In Details Page")
        self._log_step("Wait Until Element Is Visible    ${loc_block_activeItemHeader_cDetails}    ${WAIT}    There is no active tab header diaplayed in Activity section.")
        self.run_step("Wait Until Element Is Visible", "${loc_block_activeItemHeader_cDetails}", "${WAIT}", "There is no active tab header diaplayed in Activity section.")
        self._log_step("${txt_itemHeader}    Get Text    ${loc_block_activeItemHeader_cDetails}")
        _result = self.run_step("Get Text", "${loc_block_activeItemHeader_cDetails}")
        self.set_var("txt_itemHeader", _result)
        self._log_step("Return From Keyword    ${txt_itemHeader}")
        self.run_step("Return From Keyword", "${txt_itemHeader}")
        return None

    def input_text_to_edit_field_in_details_page(self, fieldname= None, text= None):
        '''Input Text To Edit Field In Details Page - MIGRATED\nInput text to specific edit field with given in details page.\n*Argument:*\n- ${text} - String of text to be entered.\n- ${fieldName} - String of field name.'''
        self._log_keyword_start("Input Text To Edit Field In Details Page")
        self.set_var("fieldname", fieldname)
        self.set_var("text", text)
        self._log_step("${type}    Set Variable If    '${fieldName}'=='Street'    textarea    input")
        _result = self.run_step("Set Variable If", "'${fieldName}'=='Street'", "textarea", "input")
        self.set_var("type", _result)
        self._log_step("${block_editInputBox_cDetails}    Replace String    ${locTemplate_block_editInputBox_cDetails}    __NAME__    ${fieldName}")
        _result = self.run_step("Replace String", "${locTemplate_block_editInputBox_cDetails}", "__NAME__", "${fieldName}")
        self.set_var("block_editInputBox_cDetails", _result)
        self._log_step("${loc}    Replace String    ${block_editInputBox_cDetails}    __TYPE__    ${type}")
        _result = self.run_step("Replace String", "${block_editInputBox_cDetails}", "__TYPE__", "${type}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Element Is Visible    ${loc}    ${WAIT}    The '${fieldName}' input box was not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc}", "${WAIT}", "The '${fieldName}' input box was not visible.")
        self._log_step("Input Text    ${loc}    ${text}")
        self.run_step("Input Text", "${loc}", "${text}")
        return None

    def get_run_time_message_in_details_page(self):
        '''Get Run Time Message In Details Page - MIGRATED\nGet the run time message text in details page.\n*Returns:*\n- ${message} - Run time message.'''
        self._log_keyword_start("Get Run Time Message In Details Page")
        self._log_step("Wait Until Element Is Visible    ${loc_txt_runTimeDisplayText_cDetails}    ${WAIT}    The run time display text was not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_txt_runTimeDisplayText_cDetails}", "${WAIT}", "The run time display text was not visible.")
        self._log_step("${message}    Get Text    ${loc_txt_runTimeDisplayText_cDetails}")
        _result = self.run_step("Get Text", "${loc_txt_runTimeDisplayText_cDetails}")
        self.set_var("message", _result)
        self._log_step("Return From Keyword    ${message}")
        self.run_step("Return From Keyword", "${message}")
        return None

    def get_text_of_subject_link_in_details_page(self):
        '''Get Text Of Subject Link In Details Page - MIGRATED\nReturns the text of subject link under Upcoming & Overdue section in Details page.\n*Returns:*\n- ${subjectLink} - Text of subject link.'''
        self._log_keyword_start("Get Text Of Subject Link In Details Page")
        self._log_step("Wait Until Element Is Visible    ${loc_link_subjectLink_cDetails}    ${WAIT}    The subject link under Upcoming & Overdue section was not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_link_subjectLink_cDetails}", "${WAIT}", "The subject link under Upcoming & Overdue section was not visible.")
        self._log_step("${subjectLink}    Get Text    ${loc_link_subjectLink_cDetails}")
        _result = self.run_step("Get Text", "${loc_link_subjectLink_cDetails}")
        self.set_var("subjectLink", _result)
        self._log_step("Return From Keyword    ${subjectLink}")
        self.run_step("Return From Keyword", "${subjectLink}")
        return None

    def click_activity_button_by_name(self, buttonname= None):
        '''Click Activity Button By Name - MIGRATED\nClicks one of the buttons at the top of the Activity Section\n*Argument(s):*\n- ${buttonName} - The name of the button to click, either "Log a Call", "New Task", or "New Event"'''
        self._log_keyword_start("Click Activity Button By Name")
        self.set_var("buttonname", buttonname)
        self._log_step("Execute Javascript    window.scrollTo(0,0);")
        self.run_step("Execute Javascript", "window.scrollTo(0,0);")
        self._log_step("Sleep    2s")
        self.run_step("Sleep", "2s")
        self._log_step("${activityButtonLoc}=    Replace String    ${loc_activityActionButton}    __NAME__     ${buttonName}")
        _result = self.run_step("Replace String", "${loc_activityActionButton}", "__NAME__", "${buttonName}")
        self.set_var("activityButtonLoc", _result)
        self._log_step("Run Keyword And Ignore Error   Set Focus To Element    ${activityButtonLoc}")
        self.run_step("Run Keyword And Ignore Error", "Set Focus To Element", "${activityButtonLoc}")
        self._log_step("Click Element Using Javascript        ${activityButtonLoc}")
        self.run_step("Click Element Using Javascript", "${activityButtonLoc}")
        self._log_step("## Edit Mode ##")
        return None

    def click_checkbox_by_name_in_edit_mode_in_details_page(self, checkbox= None):
        '''Click Checkbox By Name In Edit Mode In Details Page - MIGRATED\nCheck the checkbox by given name in Edit mode in Details page.\n*Argument(s):*\n- ${checkbox} - String of checkbox to be selected.'''
        self._log_keyword_start("Click Checkbox By Name In Edit Mode In Details Page")
        self.set_var("checkbox", checkbox)
        self._log_step("${loc_block_checkbox_cDetails}    Replace String    ${locTemplate_block_checkbox_cDetails}    __NAME__    ${checkbox}")
        _result = self.run_step("Replace String", "${locTemplate_block_checkbox_cDetails}", "__NAME__", "${checkbox}")
        self.set_var("loc_block_checkbox_cDetails", _result)
        self._log_step("Scroll To Element    ${loc_block_checkbox_cDetails}")
        self.run_step("Scroll To Element", "${loc_block_checkbox_cDetails}")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_block_checkbox_cDetails}    ${WAIT}    The '${checkbox}' checkbox was not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_block_checkbox_cDetails}", "${WAIT}", "The '${checkbox}' checkbox was not visible.")
        self._log_step("Click Element Using Javascript    ${loc_block_checkbox_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_block_checkbox_cDetails}")
        return None

    def click_hierarchy_button_on_account_details_page(self):
        '''Click Hierarchy Button On Account Details Page - MIGRATED\nClicks the hierarchy button on account Details page.'''
        self._log_keyword_start("Click Hierarchy Button On Account Details Page")
        self._log_step("Scroll To Element    ${loc_button_hierarchyButton_cDetails}")
        self.run_step("Scroll To Element", "${loc_button_hierarchyButton_cDetails}")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible    ${loc_button_hierarchyButton_cDetails}    ${WAIT}    The view hierarchy button was not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_button_hierarchyButton_cDetails}", "${WAIT}", "The view hierarchy button was not visible.")
        self._log_step("Click Element Using Javascript    ${loc_button_hierarchyButton_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_button_hierarchyButton_cDetails}")
        return None

    def close_hover_panel_on_details_page(self):
        '''Close Hover Panel On Details Page - MIGRATED\nCloses the hover panel if visible.'''
        self._log_keyword_start("Close Hover Panel On Details Page")
        self._log_step("${isDisplayed}    Run Keyword And Return Status    Element Should Be Visible     ${loc_button_closeHover_cDetails}")
        _result = self.run_step("Run Keyword And Return Status", "Element Should Be Visible", "${loc_button_closeHover_cDetails}")
        self.set_var("isDisplayed", _result)
        self._log_step("Run Keyword If    ${isDisplayed}        Click Element    ${loc_button_closeHover_cDetails}")
        self.run_step("Run Keyword If", "${isDisplayed}", "Click Element", "${loc_button_closeHover_cDetails}")
        return None

    def click_ad_quote_builder_link_in_details_page(self):
        '''Click Ad Quote Builder Link In Details Page - MIGRATED\nClick Ad Quote Builder link in details page.'''
        self._log_keyword_start("Click Ad Quote Builder Link In Details Page")
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${loc_link_adQuoteBuilder_cDetails}    10s    The Ad Quote Builder Link is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${loc_link_adQuoteBuilder_cDetails}", "10s", "The Ad Quote Builder Link is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_link_adQuoteBuilder_cDetails}")
        self.run_step("Click Element Using Javascript", "${loc_link_adQuoteBuilder_cDetails}")
        return None

    def click_specific_button_by_name_in_docusign_popup_in_details_page(self, txt_name= None):
        '''Click Specific Button By Name In DocuSign Popup In Details Page - MIGRATED\nClick specific button by name in DocuSign popup in details page.\n*Argument:*\n- ${txt_name} - Text of button name.'''
        self._log_keyword_start("Click Specific Button By Name In DocuSign Popup In Details Page")
        self.set_var("txt_name", txt_name)
        self._log_step("${btn_docusignPopup_cDetails}    Replace String    ${locTemplate_btn_docusignPopup_cDetails}    __NAME__    ${txt_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_docusignPopup_cDetails}", "__NAME__", "${txt_name}")
        self.set_var("btn_docusignPopup_cDetails", _result)
        self._log_step("Wait Until Keyword Succeeds    2m    2s    Wait Until Element Is Visible     ${btn_docusignPopup_cDetails}    ${WAIT}    The '${txt_name}' button in DocuSign popup is not visible.")
        self.run_step("Wait Until Keyword Succeeds", "2m", "2s", "Wait Until Element Is Visible", "${btn_docusignPopup_cDetails}", "${WAIT}", "The '${txt_name}' button in DocuSign popup is not visible.")
        self._log_step("Click Element Using Javascript    ${btn_docusignPopup_cDetails}")
        self.run_step("Click Element Using Javascript", "${btn_docusignPopup_cDetails}")
        return None

    def click_specific_image_button_by_name_in_details_page(self, txt_name= None):
        '''Click Specific Image Button By Name In Details Page - MIGRATED\nClicks an image button in details page.\n*Argument:*\n- ${txt_name} - Text of button name on the image.'''
        self._log_keyword_start("Click Specific Image Button By Name In Details Page")
        self.set_var("txt_name", txt_name)
        name = str(txt_name or "").strip()
        # Some Lightning sections render actions lazily; scroll first to expose the action area.
        self.run_step("Scroll Through Page")
        selectors = [
            f"xpath=//img[@alt=\"{name}\"]",
            f"xpath=//button[@title=\"{name}\" or normalize-space(.)=\"{name}\" or .//*[normalize-space(.)=\"{name}\"]]",
            f"xpath=//a[@title=\"{name}\" or normalize-space(.)=\"{name}\" or .//*[normalize-space(.)=\"{name}\"]]",
            f"xpath=//*[self::span or self::div][normalize-space(.)=\"{name}\"]/ancestor::*[self::button or self::a][1]",
            f"text={name}",
        ]
        last_error = None
        for _ in range(6):
            for scope in [self.page, *self.page.frames]:
                for selector in selectors:
                    try:
                        locator = scope.locator(selector).first
                        locator.wait_for(state="attached", timeout=2000)
                        locator.scroll_into_view_if_needed()
                        locator.wait_for(state="visible", timeout=3000)
                        locator.click(timeout=5000)
                        self.set_var("btn_imageButton_cDetails", selector)
                        return None
                    except Exception as exc:
                        last_error = exc
                        continue
                try:
                    clicked = scope.evaluate(
                        """
                        (actionName) => {
                          const normalize = (value) => (value || '').replace(/\s+/g, ' ').trim();
                          const visible = (el) => {
                            if (!el) return false;
                            const style = window.getComputedStyle(el);
                            if (style.visibility === 'hidden' || style.display === 'none') return false;
                            const rect = el.getBoundingClientRect();
                            return rect.width > 0 && rect.height > 0;
                          };

                          const candidates = Array.from(document.querySelectorAll('img, button, a, span, div'));
                          for (const el of candidates) {
                            const alt = normalize(el.getAttribute('alt'));
                            const title = normalize(el.getAttribute('title'));
                            const text = normalize(el.textContent);
                            if (alt !== actionName && title !== actionName && text !== actionName) {
                              continue;
                            }
                            const clickTarget = el.closest('button, a') || el;
                            if (!visible(clickTarget)) {
                              continue;
                            }
                            clickTarget.scrollIntoView({ block: 'center', inline: 'nearest' });
                            clickTarget.click();
                            return true;
                          }
                          return false;
                        }
                        """,
                        name,
                    )
                    if clicked:
                        self.set_var("btn_imageButton_cDetails", f"js-fallback:{name}")
                        return None
                except Exception as exc:
                    last_error = exc
            self.page.mouse.wheel(0, 1200)
            self.page.wait_for_timeout(250)
        raise AssertionError(f"The '{name}' button is not visible/clickable in Details Page.") from last_error
