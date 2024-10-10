import readConfig as readConfig
from common import request_control
from common import bizCommon as bizCom

config = readConfig.ReadConfig()

def getSystemRemarkByOrderId(orderId):
    cookies = bizCom.get_admin_cookie()
    uri = "/saasOrder/orderModify/getSystemRemarkByOrderId"

    headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

    data = f"orderId={orderId}"

    # set request control
    rc = request_control.RequestControl("POST", uri, headers, "data", data)
    # send request
    response = rc.send_request()

    return response


if __name__ == "__main__":
    res = getSystemRemarkByOrderId(1767039)
    print(res.json())