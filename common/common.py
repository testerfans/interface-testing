import requests
import read_config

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
        admin_host = config.get_admin("baseurl")
        admin_scheme = config.get_admin("scheme")

        system_host = config.get_http("baseurl")
        system_scheme = config.get_http("scheme")
        system_url = f"{system_scheme}://{system_host}"

        admin_url = f"{admin_scheme}://{admin_host}{uri}"
        # set headers
        header = {'Content-Type': 'application/x-www-form-urlencoded'}

        data = f"userName={username}&password={password}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"

        with requests.Session() as session:
            response = session.post(admin_url, data=data, headers=header)
            admin_cookie = '; '.join([f"{cookie.name}={cookie.value}" for cookie in response.cookies])

        if 'crm' not in system_url:
            return admin_cookie
        else:
            session.get(system_url)
            # 尝试获取特定的cookie值（处理多个同名token的情况）
            tokens = [cookie.value for cookie in session.cookies if cookie.name == 'token']
            if not tokens:
                return {"error": f"token not found in cookies."}
            print("tokens:", tokens)
            admin_cookie = f'token={tokens[0]}'
            return admin_cookie  # 返回找到的第一个'token'值


if __name__ == "__main__":
    print(get_admin_cookie())