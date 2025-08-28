from app.workflows.churn_workflow import route_churn

def test_route_churn_to_financial(mocker):
    mocker.patch('common.session_data_tool.get_session_data', return_value={"reason": "financeiro"})
    state = {"session_id": "test"}
    assert route_churn(state) == "financial_churn_agent"

def test_route_churn_to_churn(mocker):
    mocker.patch('common.session_data_tool.get_session_data', return_value={"reason": "other"})
    state = {"session_id": "test"}
    assert route_churn(state) == "churn_agent"