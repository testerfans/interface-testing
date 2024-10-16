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

    def queryAll(self,orderSn):
        cookies = bizCom.get_admin_cookie()
        uri = "/saasOrder/orderQuery/queryAll"

        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}

        data = (f"pageNumber=1&pageSize=10&orderIds=&startDate=2024-10-01&mobile=&customerName=&leaseType=&"
                f"stockOut=&isVirtual=0&isSoftwareService=&isSpare=&isBranchWarehouseDelivery=&endDate=2024-10-15&"
                f"authorName=&status=0&productCode=&remarkKey=&onSiteService=&isInstallSoftware=&isAssignDeliverTasks=&"
                f"orderSn={orderSn}&receiveName=&orderLevel=&productName=&isBarterAndParts=1&"
                f"softwareInfoSource=&auditType=&deliverOverTime=&urgentType=&companyName=&orderType=&"
                f"exportType=&warehouseArea=&wareHouseId=&productCondition=&isThirdSupplier=0&logisticsType=&"
                f"predictWarehouseArea=&predictWarehouse=&filterNum=")

        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()

        return response



if __name__ == "__main__":
    cs = ConsoleShipment()

    # res = cs.getSystemRemarkByOrderId(1767039)

    res = cs.queryAll(2024101220116530003)
    cgApplyDraftId = res.json().get("data").get("rows")[0].get('orderSkuDetailList')[0].get('cgApplyDraftId')
    cgApplyId = res.json().get("data").get("rows")[0].get('orderSkuDetailList')[0].get('cgApplyId')
    print(cgApplyDraftId, cgApplyId)
    res = cs.deleteApply_delete(cgApplyId)
    print(res.json())