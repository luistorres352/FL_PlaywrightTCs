from library.robot_resource_base import RobotResourceBase


class PomJsonHistoryPage(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_jsonHistoryHeader = "css=h2.mainTitle"
        self._variables["loc_jsonHistoryHeader"] = self.__loc_jsonHistoryHeader
        self.__loc_text_jsonMessage_pJsonHistory = "xpath=//tr[./td[text()='Json_Message']]/td/div"
        self._variables["loc_text_jsonMessage_pJsonHistory"] = self.__loc_text_jsonMessage_pJsonHistory
        self.__loc_jsonID = "id=Name_ileinner"
        self._variables["loc_jsonID"] = self.__loc_jsonID
        self.__loc_jsonOrderNumber = "id=CF00NF000000DhfdP_ileinner"
        self._variables["loc_jsonOrderNumber"] = self.__loc_jsonOrderNumber

    def verify_json_history_page_loaded(self):
        '''Verify Json History Page Loaded - MIGRATED\nVerifies that the Json_history page is displayed.'''
        self._log_keyword_start("Verify Json History Page Loaded")
        self._log_step("Wait Until Element Is Visible    ${loc_jsonHistoryHeader}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_jsonHistoryHeader}", "${WAIT}")
        return None

    def get_value_in_json_message_on_json_history_page(self, keys= None):
        '''Get Value In Json Message On Json History Page - MIGRATED\nReturns value in json data section on json history page\n*Argument:*\n- @{keys} - If trying to get "order_status" under "order", then input order | order status\n*Returns:*\n- ${value} - Value of the key'''
        self._log_keyword_start("Get Value In Json Message On Json History Page")
        self.set_var("keys", keys)
        self._log_step("Wait Until Element Is Visible    ${loc_text_jsonMessage_pJsonHistory}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_text_jsonMessage_pJsonHistory}", "${WAIT}")
        self._log_step("${jsonMessage}=    Get Text    ${loc_text_jsonMessage_pJsonHistory}")
        _result = self.run_step("Get Text", "${loc_text_jsonMessage_pJsonHistory}")
        self.set_var("jsonMessage", _result)
        self._log_step("${length}    Get Length    ${keys}")
        _result = self.run_step("Get Length", "${keys}")
        self.set_var("length", _result)
        self._log_step("${key}    Set Variable    ${EMPTY}")
        _result = self.run_step("Set Variable", "${EMPTY}")
        self.set_var("key", _result)
        self._log_step("FOR    ${index}    IN RANGE    ${length}")
        self.run_step("FOR", "${index}", "IN RANGE", "${length}")
        self._log_step("${isNumber}    Run Keyword And Return Status    Evaluate    int(${keys}[${index}])")
        _result = self.run_step("Run Keyword And Return Status", "Evaluate", "int(${keys}[${index}])")
        self.set_var("isNumber", _result)
        self._log_step("${key}    Set Variable If    ${isNumber}    ${key}[${keys}[${index}]]    ${key}[\"${keys}[${index}]\"]")
        _result = self.run_step("Set Variable If", "${isNumber}", "${key}[${keys}[${index}]]", "${key}[\"${keys}[${index}]\"]")
        self.set_var("key", _result)
        self._log_step("END")
        self.run_step("END")
        self._log_step("${json}    Evaluate    json.loads($jsonMessage)    json")
        _result = self.run_step("Evaluate", "json.loads($jsonMessage)", "json")
        self.set_var("json", _result)
        self._log_step("${value}    Set Variable    ${json${key}}")
        _result = self.run_step("Set Variable", "${json${key}}")
        self.set_var("value", _result)
        self._log_step("Return From Keyword    ${value}")
        self.run_step("Return From Keyword", "${value}")
        return None

    def confirm_json_id_is_as_expected(self, jsonid= None):
        '''Confirm JSON ID Is As Expected - MIGRATED\nReturns a boolean indicating if the JSON ID is displayed and correct.\n*Argument(s):*\n| ${jsonId} | String of the matching JSON ID |'''
        self._log_keyword_start("Confirm JSON ID Is As Expected")
        self.set_var("jsonid", jsonid)
        self._log_step("Wait Until Element Is Visible    ${loc_jsonID}")
        self.run_step("Wait Until Element Is Visible", "${loc_jsonID}")
        self._log_step("${text}=    Get Text    ${loc_jsonID}")
        _result = self.run_step("Get Text", "${loc_jsonID}")
        self.set_var("text", _result)
        self._log_step("${idMatch}=    Run Keyword And Return Status    Should Be Equal    ${text}    ${jsonId}")
        _result = self.run_step("Run Keyword And Return Status", "Should Be Equal", "${text}", "${jsonId}")
        self.set_var("idMatch", _result)
        self._log_step("Return From Keyword    ${idMatch}")
        self.run_step("Return From Keyword", "${idMatch}")
        return None

    def confirm_json_order_number(self, ordernumber= None):
        '''Confirm JSON Order Number - MIGRATED\nReturns a boolean indicating if the Order Number is displayed and correct.\n*Argument(s):*\n| ${orderNumber} | String of the matching Order Number |'''
        self._log_keyword_start("Confirm JSON Order Number")
        self.set_var("ordernumber", ordernumber)
        self._log_step("Wait Until Element Is Visible    ${loc_jsonOrderNumber}    ${WAIT}")
        self.run_step("Wait Until Element Is Visible", "${loc_jsonOrderNumber}", "${WAIT}")
        self._log_step("${text}=    Get Text    ${loc_jsonOrderNumber}")
        _result = self.run_step("Get Text", "${loc_jsonOrderNumber}")
        self.set_var("text", _result)
        self._log_step("${orderMatch}=    Run Keyword And Return Status    Should Be Equal    ${text}    ${orderNumber}")
        _result = self.run_step("Run Keyword And Return Status", "Should Be Equal", "${text}", "${orderNumber}")
        self.set_var("orderMatch", _result)
        self._log_step("Return From Keyword    ${orderMatch}")
        self.run_step("Return From Keyword", "${orderMatch}")
        return None
