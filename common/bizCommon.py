import readConfig as readConfig
from common import request_control
config = readConfig.ReadConfig()


def get_admin_cookie():

    uri = "/api/site/login"
    username = config.get_admin("username")
    password = config.get_admin("password")

    # set headers
    header = {'Content-Type': 'application/x-www-form-urlencoded'}

    data = f"userName={username}&password={password}&deviceType=2&deviceId=d55a71f013271a409ba4c631ae1fda61"

    # set request control
    rc = request_control.RequestControl("POST", uri, header, "data", data)
    rc.set_admin_url(uri)
    # send request
    response = rc.send_request()
    cookie_string = '; '.join([f"{cookie.name}={cookie.value}" for cookie in response.cookies])

    return cookie_string


if __name__ == "__main__":
    print(get_admin_cookie())