import json

import read_config as readConfig
from utils import request_control
from common import common as bizCom

config = readConfig.ReadConfig()


class ConsoleShipment:

    def getSystemRemarkByOrderId(sef,orderId):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/orderModify/getSystemRemarkByOrderId"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = f"orderId={orderId}"

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response

    def saasFailureDevice_getList(self, code):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasFailureDevice/getList"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = f"code={code}&wareHouseId="

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response

    def saveDeliverInfoForNewAsset(self, data):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/deliverSave/saveDeliverInfoForNewAsset"
        headers = {"Content-Type": "application/json; charset=UTF-8", "Cookie": cookies}

        data = [{"code":"AACOKREZ01A0042","jobId":"22145","workOrderJobSkuId":"24421","productId":"99494123","locationCode":"CHUSHI-WH","isSave":0,"notDeliverReasonCode":"3"}]

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "json", json.dumps(data))
        # 发送请求
        response = rc.send_request()

        return response


if __name__ == "__main__":
    cs = ConsoleShipment()
    # res = cs.getSystemRemarkByOrderId(1767039)
    res = cs.saveDeliverInfoForNewAsset()
    print(res.json())