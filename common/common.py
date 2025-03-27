import requests
import read_config

config = read_config.ReadConfig()
admin_cookie = None
crm_cookie = None
shop_cookie = None
epd_cookie = None


def get_admin_cookie():
    """ 获取admin系统登录cookie """
    global admin_cookie

    if admin_cookie is None:
        admin_url = config.get_admin_url()
        uri = "/api/site/login"
        username = config.get_admin("username")
        password = config.get_admin("password")
        admin_login_api = f"{admin_url}{uri}"
        # set headers
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        data = f"userName={username}&password={password}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"
        with requests.Session() as session:
            try:
                response = session.post(admin_login_api, data=data, headers=header)
                admin_cookie = '; '.join([f"{cookie.name}={cookie.value}" for cookie in response.cookies])
            except Exception as e:
                raise e

    return admin_cookie


def get_crm_cookie():
    """ 获取CRM系统登录cookie """
    global crm_cookie

    if crm_cookie is None:
        admin_url = config.get_admin_url()
        system_url = config.get_system_url()
        uri = "/api/site/login"
        username = config.get_admin("username")
        password = config.get_admin("password")
        admin_login_api = f"{admin_url}{uri}"
        # set headers
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        data = f"userName={username}&password={password}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"
        with requests.Session() as session:
            try:
                res = session.post(admin_login_api, data=data, headers=header, timeout=30)
                if res.status_code == 200 and res.json()['code'] == 0:
                    session.get(system_url, timeout=30)
                    # 尝试获取特定的cookie值（处理多个同名token的情况）
                    tokens = [cookie.value for cookie in session.cookies if cookie.name == 'token']
                    if not tokens:
                        return {"error": f"token not found in cookies."}
                    # print("tokens:", tokens)
                    crm_cookie = f'token={tokens[0]}'
            except Exception as e:
                raise e
    return crm_cookie  # 返回找到的第一个'token'值


def get_shop_cookie():
    """ 获取shop系统登录cookie """
    global shop_cookie
    # 先判断cookie是否存在 如果存在无需重复获取 避免调用登录接口次数太多
    if shop_cookie is None:
        # 先获取系统地址
        system_url = config.get_system_url()
        # 再获取登录所需参数
        user_name = config.get_system_account("username")
        password = config.get_system_account("password")
        auto_login = config.get_system_account("autologin")
        # 拼接登录接口
        uri = "/customer/doLogin"
        shop_login_api = f"{system_url}{uri}"
        # 设置请求头
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        # 拼接请求参数
        import time
        v = time.time()
        data = f"v={v}&phone={user_name}&password={password}&autoLogin={auto_login}&NECaptchaValidate=&accountType="
        # 发送请求
        with requests.Session() as session:
            try:
                res = session.post(shop_login_api, data=data, headers=header, timeout=30)
                if res.status_code == 200 and res.json()['code'] == 0:
                    # 尝试获取特定的cookie值（处理多个同名token的情况）
                    tokens = [cookie.value for cookie in session.cookies if cookie.name == 'token']
                    if not tokens:
                        return {"error": f"token not found in cookies."}
                    # print("tokens:", tokens)
                    shop_cookie = f'token={tokens[0]}'
            except Exception as e:
                raise e
    return shop_cookie  # 返回找到的第一个'token'值


def get_epd_cookie():
    """ 获取epandian系统登录cookie """
    global epd_cookie
    # 先判断cookie是否存在 如果存在无需重复获取 避免调用登录接口次数太多
    if epd_cookie is None:
        # 先获取系统地址
        system_url = config.get_system_url()
        # 再获取登录所需参数
        user_name = config.get_system_account("username")
        password = config.get_system_account("password")
        # 拼接登录接口
        uri = "/admin/account/login"
        epd_login_api = f"{system_url}{uri}"
        # 设置请求头
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        # 拼接请求参数
        import time
        v = time.time()
        data = f"account={user_name}&password={password}"
        # 发送请求
        with requests.Session() as session:
            try:
                res = session.post(epd_login_api, data=data, headers=header, timeout=30)
                if res.status_code == 200 and res.json()['code'] == 0:
                    # 尝试获取特定的cookie值（处理多个同名token的情况）
                    tokens = [cookie.value for cookie in session.cookies if cookie.name == 'token']
                    if not tokens:
                        return {"error": f"token not found in cookies."}
                    # print("tokens:", tokens)
                    epd_cookie = f'token={tokens[0]}'
            except Exception as e:
                raise e
    return epd_cookie  # 返回找到的第一个'token'值

def get_cms_cookie():

    cms_cookie = "uuid=1ddc4646-26e9-ab2b-96e5-382fc482c44a; ed-uuid=9aba350e-7bce-aa63-b1e8-0c5e8aaa0c10; _c_WBKFRo=S3XRwMqKuEIg2RMpEEy6kuNm3JwQekqLlcqIUiDQ; sign=fakeSign; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%22FBrhi4Pe%22%2C%22first_id%22%3A%22191c023f3821247-09c5010db20a89-4c657b58-1327104-191c023f38319e3%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfbG9naW5faWQiOiJGQnJoaTRQZSIsIiRpZGVudGl0eV9jb29raWVfaWQiOiIxOTFjMDIzZjM4MjEyNDctMDljNTAxMGRiMjBhODktNGM2NTdiNTgtMTMyNzEwNC0xOTFjMDIzZjM4MzE5ZTMifQ%3D%3D%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%24identity_login_id%22%2C%22value%22%3A%22FBrhi4Pe%22%7D%2C%22%24device_id%22%3A%22191c023f3821247-09c5010db20a89-4c657b58-1327104-191c023f38319e3%22%7D; userid=10861; SESSION=7b20ec7f-9d19-4c47-b1dd-d649e7530c5d; customerId=; PHPSESSID=9e07cf843489c570b9a3ec5fc77f1a90; ssid=9e07cf843489c570b9a3ec5fc77f1a90; userId=20572; orgId=20572; userPhone=15893953820; userName=yangliudong; userEmail=yangliudong@edianyun.com; username=yangliudong; oauserEmail=yangliudong@edianyun.com; departmentName=%E7%A0%94%E5%8F%91%E4%B8%AD%E5%BF%83; adminId=424228415; admin_user_info=%7B%22adminId%22%3A424228415%2C%22userId%22%3A20572%2C%22userName%22%3A%22yangliudong%22%2C%22userEmail%22%3A%22yangliudong%40edianyun.com%22%2C%22departmentName%22%3A%22%E7%A0%94%E5%8F%91%E4%B8%AD%E5%BF%83%22%2C%22userPhone%22%3A%2215893953820%22%7D; SERVERID=2ec3676f35119d50003d7f968de76824|1743045481|1743045408; SERVERCORSID=2ec3676f35119d50003d7f968de76824|1743045481|1743045408"
    return cms_cookie

def get_cookie():
    # 先获取系统地址
    system_url = config.get_system_url()
    # 根据系统域名来区别不同的系统 以此来判断获取不同的cookie
    if 'crm' in system_url:
        return get_crm_cookie()
    elif 'edianyun' in system_url:
        return get_shop_cookie()
    elif 'cms' in system_url:
        return get_cms_cookie()
    elif 'epandian' in system_url:
        return get_epd_cookie()
    else:
        return get_admin_cookie()


if __name__ == "__main__":
    # print(get_admin_cookie())
    # print(get_crm_cookie())
    # print(get_shop_cookie())
    print(get_cookie())
