def success_response(data=None):
    """
    成功响应
    """
    response = {"success": True}
    if data is not None:
        response["data"] = data
    return response

def error_response(message: str, error_code: str = None):
    """
    错误响应
    """
    response = {
        "success": False,
        "message": message
    }
    if error_code:
        response["error_code"] = error_code
    return response