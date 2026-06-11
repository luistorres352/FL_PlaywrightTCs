from library.robot_resource_base import RobotResourceBase


class PageCases(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../poms/pom_base_page.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__loc_txt_subject_pCase = "xpath=(//div[contains(@class,'oneContent active')]//table[contains(@class,'table')]//tbody/tr/td[2])"
        self._variables["loc_txt_subject_pCase"] = self.__loc_txt_subject_pCase

    def get_subject_value_list_on_cases_page(self):
        '''Get Subject Value List On Cases Page - MIGRATED\nGet the values of subject column on cases page.\n*Returns:*\n- ${subjectList} - The subject values in the table.'''
        self._log_keyword_start("Get Subject Value List On Cases Page")
        self._log_step("@{subjectList}    Create List")
        _result = self.run_step("Create List")
        self.set_var("subjectList", _result)
        self._log_step("${isVisible}    Run Keyword And Return Status    Wait Until Element Is Visible     ${loc_txt_subject_pCase}    ${WAIT}    The subject column in table is not visible.")
        _result = self.run_step("Run Keyword And Return Status", "Wait Until Element Is Visible", "${loc_txt_subject_pCase}", "${WAIT}", "The subject column in table is not visible.")
        self.set_var("isVisible", _result)
        self._log_step("Return From Keyword If    not ${isVisible}    ${subjectList}")
        self.run_step("Return From Keyword If", "not ${isVisible}", "${subjectList}")
        self._log_step("${count}    Get Element Count    ${loc_txt_subject_pCase}")
        _result = self.run_step("Get Element Count", "${loc_txt_subject_pCase}")
        self.set_var("count", _result)
        self._log_step("FOR    ${index}    IN RANGE    1    ${count}+1")
        self.run_step("FOR", "${index}", "IN RANGE", "1", "${count}+1")
        self._log_step("${txt_subject}    Get Text    ${loc_txt_subject_pCase}\\[${index}]")
        _result = self.run_step("Get Text", "${loc_txt_subject_pCase}\\[${index}]")
        self.set_var("txt_subject", _result)
        self._log_step("Append To List    ${subjectList}    ${txt_subject}")
        self.run_step("Append To List", "${subjectList}", "${txt_subject}")
        self._log_step("END")
        self.run_step("END")
        self._log_step("Return From Keyword    ${subjectList}")
        self.run_step("Return From Keyword", "${subjectList}")
        return None
