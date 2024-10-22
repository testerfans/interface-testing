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

        # data = [{"code":"AACOKREZ01A0042","jobId":"22145","workOrderJobSkuId":"24421","productId":"99494123","locationCode":"CHUSHI-WH","isSave":0,"notDeliverReasonCode":"3"}]

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "json", json.dumps(data))
        # 发送请求
        response = rc.send_request()

        return response

    def deleteApply_delete(sef,applyId):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasProcuremanage/deleteApply/update"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = f"applyId={applyId}&productType=1"

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response

    def queryAll(self, order_sn):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/orderQuery/queryAll"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = f"pageNumber=1&pageSize=10&isBarterAndParts=1&wareHouseId=-1&showServiceProduct=1&orderSn={order_sn}"

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response

    def modifyOrderGroupRemark(self, order_sn):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/orderModify/modifyOrderGroupRemark"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = f"orderId={order_sn}&orderGroupRemark=%E6%AD%A3%E5%B8%B8%2F"

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response

    def saveOrderSoftwareStatus(self, order_id):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/saveOrderSoftwareStatus"
        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        # 将数据转换为字典
        data_dict = [{"id": order_id, "remark": ""}]

        # 使用 json.dumps 将字典转换为 JSON 字符串
        data = f'json={json.dumps(data_dict)}'

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)

        # 发送请求
        response = rc.send_request()

        return response


if __name__ == "__main__":
    cs = ConsoleShipment()

    # res = cs.getSystemRemarkByOrderId(1767039)
    res = cs.saveOrderSoftwareStatus('1764224')
    print(res.json())