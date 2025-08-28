from app.tools.customer_tools import identify_customer_tool
import requests

def test_identify_customer_tool_success(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    expected_data = {"userID": "user-001"}
    mock_response.json.return_value = expected_data
    mocker.patch('requests.post', return_value=mock_response)
    
    result = identify_customer_tool.invoke({"cpf": "11122233344", "session_id": "test"})
    assert result == expected_data

def test_identify_customer_tool_failure(mocker):
    mocker.patch('requests.post', side_effect=requests.exceptions.RequestException("Error"))
    result = identify_customer_tool.invoke({"cpf": "11122233344", "session_id": "test"})
    assert "error" in result