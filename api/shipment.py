import read_config as readConfig
from utils import request_control
from common import common as bizCom

config = readConfig.ReadConfig()


class ConsoleShipment:

    def getSystemRemarkByOrderId(orderId):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/orderModify/getSystemRemarkByOrderId"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = f"orderId={orderId}"

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response


if __name__ == "__main__":
    cs = ConsoleShipment()
    res = cs.getSystemRemarkByOrderId(1767039)
    print(res.json())