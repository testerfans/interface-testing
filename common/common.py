import requests
import read_config
import urllib

config = read_config.ReadConfig()
admin_cookie = None
crm_cookie = None
shop_cookie = None
epd_cookie = None

def get_rea_key():
    admin_url = config.get_admin_url()
    uri = "/api/site/getREAPublicKey"
    url = f"{admin_url}{uri}"
    res = requests.get(url)
    return res.json()['data']

def get_admin_cookie():
    """ 获取admin系统登录cookie """
    global admin_cookie

    if admin_cookie is None:
        admin_url = config.get_admin_url()
        uri = "/api/site/login"
        username = config.get_admin("username")
        password = config.get_admin("password")
        encrypted_aes_key = urllib.parse.quote(config.get_admin("encryptedAESKey"))
        admin_login_api = f"{admin_url}{uri}"
        # set headers
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        data = f"userName={username}&password={password}&encryptedAESKey={encrypted_aes_key}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"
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
        encrypted_aes_key = urllib.parse.quote(config.get_admin("encryptedAESKey"))
        admin_login_api = f"{admin_url}{uri}"
        # set headers
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        data = f"userName={username}&password={password}&encryptedAESKey={encrypted_aes_key}&deviceType=2"
        with requests.Session() as session:
            try:
                res = session.post(admin_login_api, data=data, headers=header, timeout=30)
                json_data = res.json()
                ssid = json_data.get('data', {}).get('ssid')
                if res.status_code == 200 and res.json()['code'] == 0:
                    session.get(system_url, timeout=30)
                    # 尝试获取特定的cookie值（处理多个同名token的情况）
                    tokens = [cookie.value for cookie in session.cookies if cookie.name == 'token']
                    if not tokens:
                        return {"error": f"token not found in cookies."}
                    crm_cookie = f'token={tokens[0]};ssid={ssid}'

            except Exception as e:
                raise e
    return crm_cookie
    # 返回crm系统的token和admin的ssid
    # crm老电销系统，接口调用，鉴权认证方式有以下3种：
    # 1、只需要crm系统的token。 2、只需要admin系统的ssid。 3、crm系统的token和admin系统的ssid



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


def get_cookie():
    # 先获取系统地址
    system_url = config.get_system_url()
    # 根据系统域名来区别不同的系统 以此来判断获取不同的cookie
    if 'crm' in system_url:
        return get_crm_cookie()
    elif 'edianyun' in system_url:
        return get_shop_cookie()
    elif 'epandian' in system_url:
        return get_epd_cookie()
    else:
        return get_admin_cookie()


if __name__ == "__main__":
    # print(get_admin_cookie())
    # print(get_crm_cookie())
    # print(get_shop_cookie())
    print(get_cookie())
