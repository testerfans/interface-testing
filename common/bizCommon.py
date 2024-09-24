from common import configHttp
import readConfig as readConfig
localReadConfig = readConfig.ReadConfig()
localConfigHttp = configHttp.ConfigHttp()


def get_admin_cookie():
    uri = "/api/site/login"
    username = localReadConfig.get_admin("username")
    password = localReadConfig.get_admin("password")
    localConfigHttp.set_admin_url(uri)
    # set headers
    header = {'content-type': 'application/x-www-form-urlencoded'}
    localConfigHttp.set_headers(header)

    data = f"userName={username}&password={password}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"
    localConfigHttp.set_data(data)

    response = localConfigHttp.post_form()
    cookie_string = '; '.join([f"{cookie.name}={cookie.value}" for cookie in response.cookies])

    return cookie_string



if __name__ == "__main__":
    get_admin_cookie()