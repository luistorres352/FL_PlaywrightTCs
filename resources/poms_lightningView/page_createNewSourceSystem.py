from library.robot_resource_base import RobotResourceBase


class PageCreateNewSourceSystem(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_text_header_pCreateNewSourceSystem = "xpath=//h4/b[normalize-space()='Create New Source System']"
        self._variables["loc_text_header_pCreateNewSourceSystem"] = self.__loc_text_header_pCreateNewSourceSystem
        self.__locTemplate_dropdown_specifcField_pCreateNewSourceSystem = "xpath=//label[normalize-space()='__NAME__']/following::select[1]     # Replace __NAME__ with dropdown name."
        self._variables["locTemplate_dropdown_specifcField_pCreateNewSourceSystem"] = self.__locTemplate_dropdown_specifcField_pCreateNewSourceSystem
        self.__locTemplate_btn_specifcBtn_pCreateNewSourceSystem = "xpath=//input[@type='submit' and @value='__NAME__']     # Replace __NAME__ with button name."
        self._variables["locTemplate_btn_specifcBtn_pCreateNewSourceSystem"] = self.__locTemplate_btn_specifcBtn_pCreateNewSourceSystem
        self.__locTemplate_block_editInputBox_pCreateNewSourceSystem = "xpath=//div[contains(@class,'slds-form-element')][.//label[normalize-space()='__NAME__']]//input     # Replace __NAME__ with field name"
        self._variables["locTemplate_block_editInputBox_pCreateNewSourceSystem"] = self.__locTemplate_block_editInputBox_pCreateNewSourceSystem

    def _select_lightning_combobox_option(self, dropdown_name: str, option: str) -> None:
        combobox_candidates = [
            f"xpath=(//label[normalize-space()='{dropdown_name}']/following::*[@role='combobox'][1] | "
            f"//label[normalize-space()='{dropdown_name}']/following::button[@aria-haspopup='listbox'][1] | "
            f"//label[normalize-space()='{dropdown_name}']/following::input[@role='combobox'][1])",
            f"xpath=(//*[@aria-label='{dropdown_name}' and (@role='combobox' or @aria-haspopup='listbox')][1] | "
            f"//*[@aria-label[contains(.,'{dropdown_name}')]][@role='combobox' or @aria-haspopup='listbox'][1])",
            "css=[role='combobox'], button[aria-haspopup='listbox'], input[role='combobox']",
        ]

        last_error = None
        for combobox_selector in combobox_candidates:
            combobox = self.page.locator(combobox_selector).first
            try:
                combobox.wait_for(state="visible", timeout=4000)
                combobox.scroll_into_view_if_needed()
                combobox.click(timeout=4000)

                option_locator = self.page.locator(
                    f"xpath=(//*[@role='option'][normalize-space()='{option}'] | "
                    f"//*[@role='option']//*[normalize-space()='{option}']/ancestor::*[@role='option'][1] | "
                    f"//lightning-base-combobox-item[.//*[normalize-space()='{option}']] | "
                    f"//lightning-base-combobox-item//span[@title='{option}'] | "
                    f"//span[@title='{option}'][ancestor::*[@role='listbox'] or ancestor::lightning-base-combobox-item])"
                ).first
                option_locator.wait_for(state="visible", timeout=6000)
                option_locator.scroll_into_view_if_needed()
                option_locator.click(timeout=4000)
                return None
            except Exception as exc:
                last_error = exc
                continue

        raise AssertionError(f"Unable to select combobox option '{option}' for '{dropdown_name}'.") from last_error

    def _read_field_display_value(self, field_name: str) -> str | None:
        frames = [self.page] + list(self.page.frames)
        debug_notes = []
        js = """
            (label) => {
                const clean = (s) => (s || '').replace(/\\s+/g, ' ').trim();
                const td = label.closest('td');
                if (td) {
                    let sib = td.nextElementSibling;
                    while (sib) {
                        const t = clean(sib.innerText || sib.textContent);
                        if (t) return t;
                        sib = sib.nextElementSibling;
                    }
                }
                const container = label.closest('.slds-form-element');
                if (container) {
                    const staticEl = container.querySelector('.slds-form-element__static, lightning-formatted-text');
                    if (staticEl) {
                        const t = clean(staticEl.innerText || staticEl.textContent);
                        if (t) return t;
                    }
                    const select = container.querySelector('select');
                    if (select && select.selectedIndex >= 0) {
                        const opt = select.options[select.selectedIndex];
                        const t = clean(opt ? opt.textContent : select.value);
                        if (t) return t;
                    }
                    const combo = container.querySelector("[role='combobox'], button[aria-haspopup='listbox'], input[role='combobox']");
                    if (combo) {
                        const t = clean(combo.getAttribute('value') || combo.innerText || combo.textContent);
                        if (t) return t;
                    }
                }
                let node = label.nextElementSibling;
                while (node) {
                    const t = clean(node.innerText || node.textContent);
                    if (t) return t;
                    node = node.nextElementSibling;
                }
                return null;
            }
        """
        for frame in frames:
            try:
                label_loc = frame.locator(f"xpath=//label[normalize-space()='{field_name}']").first
                if label_loc.count() == 0:
                    continue
            except Exception as exc:
                debug_notes.append(f"label lookup failed: {exc}")
                continue

            try:
                value_text = label_loc.evaluate(js)
            except Exception as exc:
                debug_notes.append(f"evaluate failed: {exc}")
                continue

            if value_text:
                self.logger.warning("[SSD-FIELD-READ] field=%s value=%r", field_name, value_text)
                return value_text
            debug_notes.append("no value found in this frame")

        if debug_notes:
            self.logger.warning("[SSD-FIELD-READ-FAIL] field=%s notes=%s", field_name, debug_notes)
        return None

    def _select_option_from_any_frame(self, dropdown_name: str, option: str) -> bool:
        select_xpath = f"//label[normalize-space()='{dropdown_name}']/following::select[1]"
        norm_target = " ".join(option.split()).strip().lower()

        for frame in self.page.frames:
            try:
                select_locator = frame.locator(f"xpath={select_xpath}").first
                if select_locator.count() > 0:
                    try:
                        select_locator.scroll_into_view_if_needed()
                        exact = select_locator.select_option(label=option)
                        if exact:
                            return True
                    except Exception:
                        pass

                    options = select_locator.locator("option")
                    for idx in range(options.count()):
                        text = (options.nth(idx).inner_text() or "").strip()
                        value = (options.nth(idx).get_attribute("value") or "").strip()
                        norm_text = " ".join(text.split()).lower()
                        norm_value = " ".join(value.split()).lower()
                        if norm_target in norm_text or norm_target == norm_value or norm_target in norm_value:
                            try:
                                if value:
                                    select_locator.select_option(value=value)
                                else:
                                    select_locator.select_option(label=text)
                                return True
                            except Exception:
                                continue
            except Exception:
                continue

        return False

    def _input_value_in_any_frame(self, field_name: str, value: str) -> bool:
        label_input_xpath = f"//label[normalize-space()='{field_name}']/following::input[1]"
        selectors = [
            f"xpath={label_input_xpath}",
            f"xpath=(//*[@aria-label='{field_name}'][self::input or @role='textbox'][1] | //*[@name='{field_name}'][self::input][1])",
            "css=input[type='email'], input[name*='Email'], input[aria-label*='Email']",
        ]
        for frame in self.page.frames:
            for selector in selectors:
                try:
                    locator = frame.locator(selector).first
                    if locator.count() == 0:
                        continue
                    locator.wait_for(state="visible", timeout=5000)
                    locator.scroll_into_view_if_needed()
                    locator.fill("")
                    locator.fill(value)
                    return True
                except Exception:
                    continue
        return False

    def _click_button_in_any_frame(self, button_name: str) -> bool:
        selectors = [
            f"xpath=//input[@type='submit' and @value='{button_name}']",
            f"xpath=(//button[normalize-space()='{button_name}'] | //input[@type='button' and @value='{button_name}'])",
        ]

        for frame in self.page.frames:
            for selector in selectors:
                try:
                    locator = frame.locator(selector).first
                    if locator.count() == 0:
                        continue
                    locator.wait_for(state="visible", timeout=5000)
                    locator.scroll_into_view_if_needed()
                    locator.click(timeout=8000)
                    return True
                except Exception:
                    continue

        return False

    def verify_create_new_source_system_page_loaded(self):
        '''Verify Create New Source System Page Loaded - MIGRATED\nVerifies Create New Source System Page has loaded.'''
        self._log_keyword_start("Verify Create New Source System Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_text_header_pCreateNewSourceSystem}    ${WAIT}    The Create New Source System Page has not loaded.")
        self.run_step("Wait Until Element Is Visible", "${loc_text_header_pCreateNewSourceSystem}", "${WAIT}", "The Create New Source System Page has not loaded.")
        return None

    def select_option_under_dropdown_in_create_new_source_system_page(self, dropdown_name= None, option= None):
        '''Select Option Under Dropdown In Create New Source System Page - MIGRATED\nSelects an option under a specified dropdown in the Create New Source System Page.\n*Argument(s):*\n- ${dropdown_name} - The name of the dropdown.\n- ${option} - The option to select.'''
        self._log_keyword_start("Select Option Under Dropdown In Create New Source System Page")
        self.set_var("dropdown_name", dropdown_name)
        self.set_var("option", option)
        self._log_step("${locator}=    Replace String    ${locTemplate_dropdown_specifcField_pCreateNewSourceSystem}    __NAME__    ${dropdown_name}")
        _result = self.run_step("Replace String", "${locTemplate_dropdown_specifcField_pCreateNewSourceSystem}", "__NAME__", "${dropdown_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The dropdown '${dropdown_name}' is not visible on Create New Source System Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The dropdown '${dropdown_name}' is not visible on Create New Source System Page.")
        self._log_step("Select From List By Label    ${locator}    ${option}")
        try:
            self.run_step("Select From List By Label", "${locator}", "${option}")
        except Exception as exc:
            if self._select_option_from_any_frame(str(dropdown_name), str(option)):
                return None
            # Salesforce can render this field as a Lightning combobox instead of a native <select>.
            self.logger.warning("[SSD-DROPDOWN-FALLBACK] dropdown=%s option=%s error=%s", dropdown_name, option, exc)
            self._select_lightning_combobox_option(str(dropdown_name), str(option))
        return None

    def verify_value_of_specific_field_in_create_new_source_system_page(self, field_name= None, expected_value= None):
        '''Verify Value Of Specific Field In Create New Source System Page\nVerifies the current (read-only) value of a field on the Create New Source System Page, without attempting to change it.\n*Argument(s):*\n- ${field_name} - The name of the field.\n- ${expected_value} - The expected value.'''
        self._log_keyword_start("Verify Value Of Specific Field In Create New Source System Page")
        self.set_var("field_name", field_name)
        self.set_var("expected_value", expected_value)
        actual_value = self._read_field_display_value(str(field_name))
        if actual_value is None:
            raise AssertionError(f"Unable to read value of field '{field_name}' on Create New Source System Page.")
        normalized_actual = " ".join(actual_value.split()).strip().lower()
        normalized_expected = " ".join(str(expected_value).split()).strip().lower()
        if normalized_actual != normalized_expected:
            raise AssertionError(
                f"Field '{field_name}' has value '{actual_value}', expected '{expected_value}'."
            )
        return None

    def click_button_by_name_in_create_new_source_system_page(self, button_name= None):
        '''Click Button By Name In Create New Source System Page - MIGRATED\nClicks a button by name in the Create New Source System Page.\n*Argument(s):*\n- ${button_name} - The name of the button to click.'''
        self._log_keyword_start("Click Button By Name In Create New Source System Page")
        self.set_var("button_name", button_name)
        self._log_step("${locator}=    Replace String    ${locTemplate_btn_specifcBtn_pCreateNewSourceSystem}    __NAME__    ${button_name}")
        _result = self.run_step("Replace String", "${locTemplate_btn_specifcBtn_pCreateNewSourceSystem}", "__NAME__", "${button_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The button '${button_name}' is not visible on Create New Source System Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The button '${button_name}' is not visible on Create New Source System Page.")
        self._log_step("Click Element Using Javascript    ${locator}")
        try:
            self.run_step("Click Element Using Javascript", "${locator}")
        except Exception as exc:
            if self._click_button_in_any_frame(str(button_name)):
                return None
            raise AssertionError(f"Unable to click button '{button_name}' in Create New Source System Page.") from exc
        return None

    def input_value_into_specific_field_in_create_new_source_system_page(self, field_name= None, value= None):
        '''Input Value Into Specific Field In Create New Source System Page - MIGRATED\nInputs a value into a specific field in the Create New Source System Page.\n*Argument(s):*\n- ${field_name} - The name of the field.\n- ${value} - The value to input.'''
        self._log_keyword_start("Input Value Into Specific Field In Create New Source System Page")
        self.set_var("field_name", field_name)
        self.set_var("value", value)
        self._log_step("${locator}=    Replace String    ${locTemplate_block_editInputBox_pCreateNewSourceSystem}    __NAME__    ${field_name}")
        _result = self.run_step("Replace String", "${locTemplate_block_editInputBox_pCreateNewSourceSystem}", "__NAME__", "${field_name}")
        self.set_var("locator", _result)
        self._log_step("Wait Until Element Is Visible    ${locator}    ${WAIT}    The input box for field '${field_name}' is not visible on Create New Source System Page.")
        self.run_step("Wait Until Element Is Visible", "${locator}", "${WAIT}", "The input box for field '${field_name}' is not visible on Create New Source System Page.")
        self._log_step("Input Text    ${locator}    ${value}")
        try:
            self.run_step("Input Text", "${locator}", "${value}")
        except Exception as exc:
            if self._input_value_in_any_frame(str(field_name), str(value)):
                return None
            raise AssertionError(f"Unable to input value for field '{field_name}' in Create New Source System Page.") from exc
        return None
