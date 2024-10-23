import os
import requests


proDir = os.path.split(os.path.realpath(__file__))[0]


def request_type_for_file():  # TODO:目前还未实现文件上传的请求，文件请求上传报错
    # self.set_url(self.uri)

    res = requests.request(
        method=method,
        url=url,
        headers=headers,
        data=None,
        files=files,
    )
    return res


if __name__ == '__main__':
    method = "POST"
    url = "https://test-console.edianzu.cn/saasExpress/statistics/invoice/import"

    cookies = "PHPSESSID=c7e26f8314458ff1e9ac90247bb5a8e3; ssid=c7e26f8314458ff1e9ac90247bb5a8e3; userId=20125; orgId=20125; userPhone=15120069282; userName=wuyue; userEmail=wuyue1@edianyun.com; username=wuyue; oauserEmail=wuyue1@edianyun.com; departmentName=%E7%A0%94%E5%8F%91%E4%B8%AD%E5%BF%83; adminId=424227301; SERVERID=2ec3676f35119d50003d7f968de76824|1728613424|1728613424; SERVERCORSID=2ec3676f35119d50003d7f968de76824|1728613424|1728613424"
    headers = {"Cookie": cookies} # 不能手动指定Content-Type，让requests库自动构建
    files = {}
    filenames = "api_case.xlsx,api_case.xlsx"
    if filenames:
        file_list = filenames.split(',')
        for file in file_list:
            # 构建文件路径
            file_path = os.path.join(proDir, file)
            # 检查文件是否存在
            if os.path.exists(file_path):
                files["file"] = ('api_case.xlsx', open('api_case.xlsx', 'rb'))
                print(files)
            else:
                print(f"{file_path} 不存在")
    else:
        print("没有选择要上传的文件。")


    response = request_type_for_file()
    print(response.status_code)
    print(response.json())

