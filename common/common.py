import json
import read_config
from utils import request_control
import re

config = read_config.ReadConfig()

admin_cookie = None
ssid = None

def get_admin_cookie():
    """ 获取admin系统登录cookie """
    global admin_cookie

    if admin_cookie is None:
        uri = "/api/site/login"
        username = config.get_admin("username")
        password = config.get_admin("password")

        # set headers
        header = {'Content-Type': 'application/x-www-form-urlencoded'}

        data = f"userName={username}&password={password}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"

        # 实例化请求控制类
        rc = request_control.RequestControl("POST", uri, header, "data", data)
        # rc.set_admin_url(uri)
        # 发送请求拼接cookie
        response = rc.send_request()

        admin_cookie = '; '.join([f"{cookie.name}={cookie.value}" for cookie in response.cookies])

        # 使用正则表达式提取 ssid 的值
        match = re.search(r'ssid=([^;]+)', admin_cookie)

        # 检查是否找到 ssid
        if match:
            ssid = match.group(1)
            admin_cookie = f"{admin_cookie};token={ssid}"
            # print(f'SSID: {ssid}')
        else:
            print('SSID not found')

    # print(admin_cookie)

    return admin_cookie


if __name__ == "__main__":
    print(get_admin_cookie())