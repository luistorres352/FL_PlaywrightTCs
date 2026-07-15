from library.robot_resource_base import RobotResourceBase


class PomOpportunitiesEditDetailsPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_checkbox_paperContract_pOpportunitiesEditDetail = "xpath=//td[./label[text()='Paper Contract']]/following-sibling::td/input"
        self._variables["loc_checkbox_paperContract_pOpportunitiesEditDetail"] = self.__loc_checkbox_paperContract_pOpportunitiesEditDetail
        self.__loc_dropdown_stage_pOpportunitiesEditDetail = "css=div.requiredInput select"
        self._variables["loc_dropdown_stage_pOpportunitiesEditDetail"] = self.__loc_dropdown_stage_pOpportunitiesEditDetail
        self.__loc_btn_save_pOpportunitiesEditDetail = "xpath=//input[@name='save']"
        self._variables["loc_btn_save_pOpportunitiesEditDetail"] = self.__loc_btn_save_pOpportunitiesEditDetail
        self.__loc_editOpportunityNameInput = "xpath=//td[.//label[text()='Opportunity Name']]/following-sibling::td//input"
        self._variables["loc_editOpportunityNameInput"] = self.__loc_editOpportunityNameInput
        self.__loc_editOpportunityAccountLookupButton = "xpath=//a[contains(@title, 'Account Name')]"
        self._variables["loc_editOpportunityAccountLookupButton"] = self.__loc_editOpportunityAccountLookupButton
        self.__loc_editOpportunityLookupInput = "css=input#lksrch"
        self._variables["loc_editOpportunityLookupInput"] = self.__loc_editOpportunityLookupInput
        self.__loc_editOpportunityLookupGoButton = "css=input[name='go']"
        self._variables["loc_editOpportunityLookupGoButton"] = self.__loc_editOpportunityLookupGoButton
        self.__loc_editOpportunityCampaignLookupButton = "xpath=//a[contains(@title, 'Primary Campaign')]"
        self._variables["loc_editOpportunityCampaignLookupButton"] = self.__loc_editOpportunityCampaignLookupButton
        self.__loc_editOpportunityClosedDateLink = "css=div.requiredInput span.dateFormat a"
        self._variables["loc_editOpportunityClosedDateLink"] = self.__loc_editOpportunityClosedDateLink
        self.__loc_editOpportunityLookupFirstResult = "css=tr.dataRow a"
        self._variables["loc_editOpportunityLookupFirstResult"] = self.__loc_editOpportunityLookupFirstResult
        self.__loc_dropdown_team_pOpportunitiesEditDetails = "xpath=//tr[./td/label[contains(text(),'Team')]]//select"
        self._variables["loc_dropdown_team_pOpportunitiesEditDetails"] = self.__loc_dropdown_team_pOpportunitiesEditDetails
        self.__loc_text_header_pOpportunityEdit = "xpath=//h2[contains(text(),'Opportunity Edit')]"
        self._variables["loc_text_header_pOpportunityEdit"] = self.__loc_text_header_pOpportunityEdit
        self.__loc_textbox_primaryCampaignSource_pOpportunitiesEdit = "xpath=//td[./label[contains(text(),'Primary Campaign Source')]]/following-sibling::td/span/input"
        self._variables["loc_textbox_primaryCampaignSource_pOpportunitiesEdit"] = self.__loc_textbox_primaryCampaignSource_pOpportunitiesEdit
        self.__locTemplate_button_selectOption_pOpportunitiesEdit = "xpath=//*[./label[text()='__TEXT__']]//button"
        self._variables["locTemplate_button_selectOption_pOpportunitiesEdit"] = self.__locTemplate_button_selectOption_pOpportunitiesEdit
        self.__locTemplate_block_byOption_pOpportunityEdit = "xpath=//*[./label[text()='Profile Type']]//lightning-base-combobox//lightning-base-combobox-item//span[contains(@class,'slds-media__body')][contains(.,'__TEXT__')]"
        self._variables["locTemplate_block_byOption_pOpportunityEdit"] = self.__locTemplate_block_byOption_pOpportunityEdit
        self.__locTemplate_textbox_byFieldText_pOpportunityEdit = "xpath=//td[.//label[text()='__TEXT__']]/following-sibling::td//input[not(@type='hidden')]"
        self._variables["locTemplate_textbox_byFieldText_pOpportunityEdit"] = self.__locTemplate_textbox_byFieldText_pOpportunityEdit

    def select_paper_contract_checkbox_on_opportunities_edit_details_page(self):
        '''Select Paper Contract Checkbox On Opportunities Edit Details Page - MIGRATED\nClicks and selects the Paper Contract checbox.'''
        self._log_keyword_start("Select Paper Contract Checkbox On Opportunities Edit Details Page")
        self._log_step("Wait Until Element Is Visible    ${loc_checkbox_paperContract_pOpportunitiesEditDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_checkbox_paperContract_pOpportunitiesEditDetail}", "${WAIT}")
        self._log_step("Select Checkbox    ${loc_checkbox_paperContract_pOpportunitiesEditDetail}")
        self.run_step("Select Checkbox", "${loc_checkbox_paperContract_pOpportunitiesEditDetail}")
        return None

    def select_stage_option_on_opportunities_edit_details_page(self, option= None):
        '''Select Stage Option On Opportunities Edit Details Page - MIGRATED\nSelects an option from the Stage list dropdown.\n*Argument(s):* ${option} - String of a matching option from the dropdown.'''
        self._log_keyword_start("Select Stage Option On Opportunities Edit Details Page")
        self.set_var("option", option)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_stage_pOpportunitiesEditDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_stage_pOpportunitiesEditDetail}", "${WAIT}")
        self._log_step("Select From List    ${loc_dropdown_stage_pOpportunitiesEditDetail}    ${option}")
        self.run_step("Select From List", "${loc_dropdown_stage_pOpportunitiesEditDetail}", "${option}")
        return None

    def click_save_button_on_opportunities_edit_details_page(self):
        '''Click Save Button On Opportunities Edit Details Page - MIGRATED\nClicks the Save button in the Opportunity Edit page.'''
        self._log_keyword_start("Click Save Button On Opportunities Edit Details Page")
        lightning_save_selectors = [
            "xpath=//button[normalize-space()='Save']",
            "xpath=//button[@name='SaveEdit']",
            "xpath=//footer//*[self::button or self::a][normalize-space()='Save']",
        ]
        for selector in lightning_save_selectors:
            try:
                button = self.page.locator(selector).first
                button.wait_for(state="visible", timeout=5000)
                button.scroll_into_view_if_needed(timeout=3000)
                try:
                    button.click(timeout=5000)
                except Exception:
                    button.click(force=True, timeout=5000)
                self.page.wait_for_timeout(1200)
                self.verify_success_toast_message_on_opportunity_edit_page("Opportunity")
                return None
            except Exception:
                continue
        self._log_step("Wait Until Element Is Visible    ${loc_btn_save_pOpportunitiesEditDetail}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_btn_save_pOpportunitiesEditDetail}", "${WAIT}")
        self._log_step("Click Element    ${loc_btn_save_pOpportunitiesEditDetail}")
        self.run_step("Click Element", "${loc_btn_save_pOpportunitiesEditDetail}")
        self._log_step("Wait Until Keyword Succeeds    60s    5s    Element Should Not Be Visible    ${loc_btn_save_pOpportunitiesEditDetail}")
        self.run_step("Wait Until Keyword Succeeds", "60s", "5s", "Element Should Not Be Visible", "${loc_btn_save_pOpportunitiesEditDetail}")
        return None

    def verify_success_toast_message_on_opportunity_edit_page(self, expected_text= None):
        '''Verify Success Toast Message On Opportunity Edit Page - MIGRATED\nVerifies success toast appears after save on Opportunity edit page.\n*Argument:*\n- ${expected_text} - Optional text that should exist in toast message.'''
        self._log_keyword_start("Verify Success Toast Message On Opportunity Edit Page")
        self.set_var("expected_text", expected_text)

        toast_container = self.page.locator(
            "css=div.forceToastMessage[data-key='success'], div.slds-notify--toast.forceToastMessage[data-key='success']"
        ).first
        toast_message = self.page.locator(
            "css=div.forceToastMessage[data-key='success'] .toastMessage, div.forceToastMessage[data-key='success'] .forceActionsText"
        ).first

        toast_container.wait_for(state="visible", timeout=12000)
        toast_message.wait_for(state="visible", timeout=12000)
        message_text = (toast_message.inner_text(timeout=3000) or "").strip()
        if not message_text:
            raise AssertionError("Opportunity save success toast appeared but message text was empty.")

        lowered = message_text.lower()
        if "saved" not in lowered:
            raise AssertionError(f"Unexpected Opportunity save toast message: '{message_text}'")

        expected_value = str(expected_text or "").strip().lower()
        if expected_value and expected_value not in lowered:
            raise AssertionError(
                f"Opportunity save toast did not contain expected text '{expected_text}'. Actual message: '{message_text}'"
            )

        self.set_var("LAST_SUCCESS_TOAST_MESSAGE", message_text)
        return None

    def enter_new_opportunity_name(self, opportunityname= None):
        '''Enter New Opportunity Name - MIGRATED\nEnters the String in the Opportunity Name input.\n*Argument(s):* The string of the Opportunity Name'''
        self._log_keyword_start("Enter New Opportunity Name")
        self.set_var("opportunityname", opportunityname)
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityNameInput}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityNameInput}")
        self._log_step("Input Text    ${loc_editOpportunityNameInput}    ${opportunityName}")
        self.run_step("Input Text", "${loc_editOpportunityNameInput}", "${opportunityName}")
        return None

    def enter_new_opportunity_account_name(self, accountname= None):
        '''Enter New Opportunity Account Name - MIGRATED\nClicks the Account lookup button and enters the string into the Account Lookup window.\n*Argument(s):* ${accountName} - String of the account that will be searched for.'''
        self._log_keyword_start("Enter New Opportunity Account Name")
        self.set_var("accountname", accountname)
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityAccountLookupButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityAccountLookupButton}")
        self._log_step("Click Element    ${loc_editOpportunityAccountLookupButton}")
        self.run_step("Click Element", "${loc_editOpportunityAccountLookupButton}")
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityLookupInput}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityLookupInput}")
        self._log_step("Input Text    ${loc_editOpportunityLookupInput}    ${accountName}")
        self.run_step("Input Text", "${loc_editOpportunityLookupInput}", "${accountName}")
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityLookupGoButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityLookupGoButton}")
        self._log_step("Click Element    ${loc_editOpportunityLookupGoButton}")
        self.run_step("Click Element", "${loc_editOpportunityLookupGoButton}")
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityLookupFirstResult}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityLookupFirstResult}")
        self._log_step("Click Element    ${loc_editOpportunityLookupFirstResult}")
        self.run_step("Click Element", "${loc_editOpportunityLookupFirstResult}")
        return None

    def click_new_opportunity_close_date_link(self):
        '''Click New Opportunity Close Date Link - MIGRATED\nClicks the date link displayed next to the Close Date input field.'''
        self._log_keyword_start("Click New Opportunity Close Date Link")
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityClosedDateLink}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityClosedDateLink}")
        self._log_step("Click Element    ${loc_editOpportunityClosedDateLink}")
        self.run_step("Click Element", "${loc_editOpportunityClosedDateLink}")
        return None

    def enter_new_opportunity_primary_campaign(self):
        '''Enter New Opportunity Primary Campaign - MIGRATED\nClicks the Primary Campaign Source lookup button and clicks the first result.'''
        self._log_keyword_start("Enter New Opportunity Primary Campaign")
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityCampaignLookupButton}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityCampaignLookupButton}")
        self._log_step("Click Element    ${loc_editOpportunityCampaignLookupButton}")
        self.run_step("Click Element", "${loc_editOpportunityCampaignLookupButton}")
        self._log_step("Wait Until Element Is Visible    ${loc_editOpportunityLookupFirstResult}")
        self.run_step("Wait Until Element Is Visible", "${loc_editOpportunityLookupFirstResult}")
        self._log_step("Click Element    ${loc_editOpportunityLookupFirstResult}")
        self.run_step("Click Element", "${loc_editOpportunityLookupFirstResult}")
        return None

    def select_team_option_on_oppoturnities_edit_details_page(self, index= None):
        '''Select Team Option On Oppoturnities Edit Details Page - MIGRATED\nSelects option in team dropdown by index\n*Argument:*\n- ${index} - Index of option to select'''
        self._log_keyword_start("Select Team Option On Oppoturnities Edit Details Page")
        self.set_var("index", index)
        self._log_step("Wait Until Element Is Visible    ${loc_dropdown_team_pOpportunitiesEditDetails}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_dropdown_team_pOpportunitiesEditDetails}", "${WAIT}")
        self._log_step("Select From List By Index    ${loc_dropdown_team_pOpportunitiesEditDetails}    ${index}")
        self.run_step("Select From List By Index", "${loc_dropdown_team_pOpportunitiesEditDetails}", "${index}")
        return None

    def verify_opportunity_edit_page_loaded(self):
        '''Verify Opportunity Edit Page Loaded - MIGRATED\nVerifies opportunity edit page loaded'''
        self._log_keyword_start("Verify Opportunity Edit Page Loaded")
        if "/lightning/r/Opportunity/" in str(self.page.url or "") and "/edit" in str(self.page.url or ""):
            lightning_ready_selectors = [
                "xpath=//button[normalize-space()='Save']",
                "xpath=//button[@name='SaveEdit']",
                "xpath=//records-record-layout[contains(@class,'edit')]",
                "xpath=//div[contains(@class,'modal-container') and .//button[normalize-space()='Save']]",
            ]
            for selector in lightning_ready_selectors:
                try:
                    self.page.locator(selector).first.wait_for(state="visible", timeout=5000)
                    return None
                except Exception:
                    continue
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pOpportunityEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pOpportunityEdit}", "${WAIT}")
        return None

    def enter_text_into_primary_campaign_source_on_opportunities_edit_page(self, text= None):
        '''Enter Text Into Primary Campaign Source On Opportunities Edit Page - MIGRATED\nEnters text into primary campaign source field on opportunities edit page\n*Argument:*\n- ${text} - Text to enter'''
        self._log_keyword_start("Enter Text Into Primary Campaign Source On Opportunities Edit Page")
        self.set_var("text", text)
        self._log_step("Wait Until Element Is Visible    ${loc_textbox_primaryCampaignSource_pOpportunitiesEdit}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_textbox_primaryCampaignSource_pOpportunitiesEdit}", "${WAIT}")
        self._log_step("Input Text    ${loc_textbox_primaryCampaignSource_pOpportunitiesEdit}    ${text}")
        self.run_step("Input Text", "${loc_textbox_primaryCampaignSource_pOpportunitiesEdit}", "${text}")
        return None

    def select_option_on_opportunity_edit_page(self, field= None, option= None):
        '''Select Option On Opportunity Edit Page - MIGRATED\nSelects option in specific dropdown by given text on opportunity edit page\n*Argument:*\n- ${field} - Field of dropdown\n- ${option} - Option to select'''
        self._log_keyword_start("Select Option On Opportunity Edit Page")
        self.set_var("field", field)
        self.set_var("option", option)
        self._log_step("${loc_button_selectOption}    Replace String    ${locTemplate_button_selectOption_pOpportunitiesEdit}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_button_selectOption_pOpportunitiesEdit}", "__TEXT__", "${field}")
        self.set_var("loc_button_selectOption", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_button_selectOption}    ${WAIT}    The button of selection is not visible.")
        self.run_step("Wait Until Element Is Visible", "${loc_button_selectOption}", "${WAIT}", "The button of selection is not visible.")
        self._log_step("Click Element Using Javascript    ${loc_button_selectOption}")
        self.run_step("Click Element Using Javascript", "${loc_button_selectOption}")
        self._log_step("${loc_block_byOption}    Replace String    ${locTemplate_block_byOption_pOpportunityEdit}    __TEXT__    ${option}")
        _result = self.run_step("Replace String", "${locTemplate_block_byOption_pOpportunityEdit}", "__TEXT__", "${option}")
        self.set_var("loc_block_byOption", _result)
        self._log_step("Wait Until Element Is Visible    ${loc_block_byOption}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_block_byOption}", "${WAIT}")
        self._log_step("Click Element Using Javascript    ${loc_block_byOption}")
        self.run_step("Click Element Using Javascript", "${loc_block_byOption}")
        return None

    def enter_text_into_specific_field_on_opportunity_edit_page(self, field= None, text= None):
        '''Enter Text Into Specific Field On Opportunity Edit Page - MIGRATED\nEnters text into field by given text on opportunity edit page\n*Argument:*\n- ${field} - Text of field\n- ${text} - Text to enter'''
        self._log_keyword_start("Enter Text Into Specific Field On Opportunity Edit Page")
        self.set_var("field", field)
        self.set_var("text", text)
        self._log_step("${textboxLocator}    Replace String    ${locTemplate_textbox_byFieldText_pOpportunityEdit}    __TEXT__    ${field}")
        _result = self.run_step("Replace String", "${locTemplate_textbox_byFieldText_pOpportunityEdit}", "__TEXT__", "${field}")
        self.set_var("textboxLocator", _result)
        try:
            self._log_step("Wait Until Element Is Visible    ${textboxLocator}    ${WAIT}")
            self.run_step("Wait Until Element Is Visible", "${textboxLocator}", "${WAIT}")
            self._log_step("Input Text    ${textboxLocator}    ${text}")
            self.run_step("Input Text", "${textboxLocator}", "${text}")
            return None
        except Exception:
            pass

        field_name = str(field or "")
        field_value = "" if text is None else str(text)
        lightning_input_selectors = [
            f"xpath=//label[normalize-space()='{field_name}']/following::input[not(@type='hidden')][1]",
            f"xpath=//*[self::label or self::span][normalize-space()='{field_name}']/ancestor::*[contains(@class,'slds-form-element')][1]//input[not(@type='hidden')]",
            f"xpath=//*[self::label or self::span][normalize-space()='{field_name}']/ancestor::*[contains(@class,'slds-form-element')][1]//textarea",
        ]
        for selector in lightning_input_selectors:
            try:
                textbox = self.page.locator(selector).first
                textbox.wait_for(state="visible", timeout=5000)
                textbox.scroll_into_view_if_needed(timeout=3000)
                textbox.fill(field_value, timeout=5000)
                return None
            except Exception:
                continue
        raise AssertionError(f"Could not input field '{field_name}' on Opportunity edit page.")

    def select_first_lookup_suggestion_on_opportunity_edit_page(self, field= None, expected_text= None):
        '''Select First Lookup Suggestion On Opportunity Edit Page - MIGRATED\nClicks search icon and selects lookup suggestion for a field on Opportunity edit page.\n*Argument:*\n- ${field} - Text of field label.\n- ${expected_text} - Preferred text expected in suggestion (falls back to first option).'''
        self._log_keyword_start("Select First Lookup Suggestion On Opportunity Edit Page")
        self.set_var("field", field)
        self.set_var("expected_text", expected_text)
        field_name = str(field or "")
        expected_value = str(expected_text or "").strip().lower()
        expected_norm = " ".join(expected_value.split())

        field_container = self.page.locator(
            f"xpath=(//*[self::label or self::span][normalize-space()='{field_name}']/ancestor::*[contains(@class,'slds-form-element') or contains(@class,'forceSearchInputLookupDesktop') or @data-target-selection-name][1])[1]"
        )
        field_container.wait_for(state="visible", timeout=10000)
        field_container.first.scroll_into_view_if_needed(timeout=3000)

        # Standard SSD flow: press Enter in input, then click 'Show more results' (actionAdvancedSearch).
        search_option_clicked = False
        for _ in range(8):
            try:
                field_input = field_container.locator("input:not([type='hidden'])").first
                field_input.wait_for(state="visible", timeout=2000)
                field_input.scroll_into_view_if_needed(timeout=2000)
                field_input.click(timeout=2000)
                field_input.press("Enter", timeout=2000)
            except Exception:
                pass

            try:
                search_option = field_container.locator(
                    "css=lightning-base-combobox-item[data-value='actionAdvancedSearch']"
                ).first
                search_option.wait_for(state="visible", timeout=1200)
                search_option.click(force=True, timeout=2500)
                search_option_clicked = True
                break
            except Exception:
                pass

            try:
                global_search_option = self.page.locator(
                    "xpath=(//lightning-base-combobox-item[@data-value='actionAdvancedSearch'])[1]"
                ).first
                global_search_option.wait_for(state="visible", timeout=1200)
                global_search_option.click(force=True, timeout=2500)
                search_option_clicked = True
                break
            except Exception:
                pass

            self.page.wait_for_timeout(400)

        if not search_option_clicked:
            raise AssertionError(
                f"Could not click 'Show more results' lookup option for field '{field_name}' on Opportunity edit page."
            )

        self.page.wait_for_timeout(700)

        # Advanced search modal flow: select first row radio via label click, verify checked, then click Select.
        for _ in range(10):
            try:
                # Wait for the advanced search popup table to appear.
                modal_radio_input = self.page.locator(
                    "css=lightning-primitive-cell-checkbox input[type='radio'], td[data-col-key-value*='SELECTABLE_CHECKBOX'] input[type='radio']"
                ).first
                modal_radio_input.wait_for(state="attached", timeout=800)

                # Click the label (slds-radio_faux span) — LWC intercepts direct input clicks.
                radio_label = self.page.locator(
                    "css=lightning-primitive-cell-checkbox label.slds-radio__label, td[data-col-key-value*='SELECTABLE_CHECKBOX'] label.slds-radio__label"
                ).first
                radio_label.wait_for(state="visible", timeout=1000)
                radio_label.scroll_into_view_if_needed(timeout=2000)
                try:
                    radio_label.click(timeout=2000)
                except Exception:
                    radio_label.click(force=True, timeout=2000)

                # Verify the radio is now checked; fallback to JS dispatch if not.
                self.page.wait_for_timeout(400)
                is_checked = modal_radio_input.is_checked()
                if not is_checked:
                    self.page.evaluate(
                        """(el) => {
                            el.checked = true;
                            el.dispatchEvent(new Event('change', { bubbles: true }));
                            el.dispatchEvent(new MouseEvent('click', { bubbles: true }));
                        }""",
                        modal_radio_input.element_handle()
                    )
                    self.page.wait_for_timeout(400)

                # Now click the Select button — it should be enabled after radio is checked.
                select_button = self.page.locator(
                    "xpath=(//div[@role='dialog' or contains(@class,'modal')]//*[self::button or self::a][normalize-space()='Select' and not(@disabled)])[1]"
                ).first
                select_button.wait_for(state="visible", timeout=5000)
                try:
                    select_button.click(timeout=3000)
                except Exception:
                    select_button.click(force=True, timeout=3000)
                self.page.wait_for_timeout(700)
                return None
            except Exception:
                self.page.wait_for_timeout(500)

        raise AssertionError(
            f"Could not select first result and click Select in advanced lookup popup for field '{field_name}' on Opportunity edit page."
        )
