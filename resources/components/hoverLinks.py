from library.robot_resource_base import RobotResourceBase


class HoverLinks(RobotResourceBase):
    """Auto-migrated from Robot Framework resource file."""

    DEPENDENT_RESOURCES = [
        "../main.robot",
    ]
    DEPENDENT_LIBRARIES = [
    ]

    def __init__(self, page, context=None, logger=None):
        super().__init__(page=page, context=context, logger=logger)
        self.__locTemplate_span_listHoverLink_pOrdersDetail = "xpath=//a/span[@class='listTitle' and contains(text(),'_NAME_')]    # Replace _NAME_ with the name of the link wanted"
        self._variables["locTemplate_span_listHoverLink_pOrdersDetail"] = self.__locTemplate_span_listHoverLink_pOrdersDetail

    def click_hover_link_by_name_on_hover_links_component(self, name= None):
        '''Click Hover Link By Name On Hover Links Component - MIGRATED\nClick hover link based on the name given\n*Arguments*\n| ${name} | Name of the link |'''
        self._log_keyword_start("Click Hover Link By Name On Hover Links Component")
        self.set_var("name", name)
        self._log_step("${loc}    Replace String    ${locTemplate_span_listHoverLink_pOrdersDetail}    _NAME_    ${name}")
        _result = self.run_step("Replace String", "${locTemplate_span_listHoverLink_pOrdersDetail}", "_NAME_", "${name}")
        self.set_var("loc", _result)
        self._log_step("Wait Until Element Is Visible    ${loc}    ${WAIT}    Hover Link did not load (${loc})")
        self.run_step("Wait Until Element Is Visible", "${loc}", "${WAIT}", "Hover Link did not load (${loc})")
        self._log_step("Click Element    ${loc}")
        self.run_step("Click Element", "${loc}")
        return None
