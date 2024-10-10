from common import configHttp as ConfigHttp
from common import bizCommon as bizCom

configHttp = ConfigHttp.ConfigHttp()
def getSystemRemarkByOrderId(orderId):
    cookies = bizCom.get_admin_cookie()

    configHttp.set_method("POST")

    configHttp.set_url("/saasOrder/orderModify/getSystemRemarkByOrderId")

    header = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

    configHttp.set_headers(header)

    payload = f"orderId={orderId}"

    configHttp.set_data(payload)

    response = configHttp.post_form()

    print(len(response.json()['data']))



if __name__ == "__main__":
    getSystemRemarkByOrderId(1767039)