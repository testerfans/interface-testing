import requests
import read_config

config = read_config.ReadConfig()
admin_cookie = None
crm_cookie = None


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
    """ 获取admin系统登录cookie """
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
                    print("tokens:", tokens)
                    crm_cookie = f'token={tokens[0]}'
            except Exception as e:
                raise e
    return crm_cookie  # 返回找到的第一个'token'值

def get_shop_cookie():
    pass
def get_cookie():
    system_url = config.get_system_url()
    if 'crm' in system_url:
        return get_crm_cookie()
    elif 'edianyun' in system_url:
        return get_shop_cookie()
    else:
        return get_admin_cookie()


if __name__ == "__main__":
    print(get_admin_cookie())
    print(get_crm_cookie())
