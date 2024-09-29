import requests
import readConfig as readConfig
from common.log import MyLog as Log
import json
import os

localReadConfig = readConfig.ReadConfig()
log = Log.get_log()
logger = log.get_logger()
proDir = readConfig.proDir
class ConfigHttp:

    def __init__(self):
        global scheme, host, port, timeout,admin_host, admin_scheme
        scheme = localReadConfig.get_http("scheme")
        host = localReadConfig.get_http("baseurl")
        admin_host = localReadConfig.get_admin("baseurl")
        admin_scheme = localReadConfig.get_admin("scheme")
        port = localReadConfig.get_http("port")
        timeout = localReadConfig.get_http("timeout")
        self.headers = {}
        self.params = {}
        self.data = {}
        self.url = None
        self.files = {}
        self.state = 0

    def set_method(self, method):
        """
        set http method
        :param method:
        :return:
        """
        self.method = method
    def set_url(self, uri):
        """
        set url
        :param: interface url
        :return:
        """
        if uri.startswith('/'):
            self.url = scheme+'://'+host + uri
        else:
            self.url = scheme+'://'+host+'/' + uri

    def set_admin_url(self, uri):
        """
        set url
        :param: interface url
        :return:
        """
        if uri.startswith('/'):
            self.url = admin_scheme +'://'+admin_host+ uri
        else:
            self.url = admin_scheme +'://'+admin_host+'/'+ uri

    def set_headers(self, headers):
        """
        set headers
        :param header:
        :return:
        """
        # 判断content-type是否为空，为空则不设置
        self.headers = headers

    def set_params(self, param):
        """
        set params
        :param param:
        :return:
        """
        self.params = param

    def set_data(self, data):
        """
        set data
        :param data:
        :return:
        """
        self.data = data

    def set_files(self, filename):
        """
        Set upload files.
        :param filename: name of the file to be uploaded.
        :return: None
        """
        if filename:
            # 构建文件路径
            file_path = os.path.join(proDir, 'testFile', 'upload', filename)

            # 检查文件是否存在
            if os.path.exists(file_path):
                # 使用 with 语句确保文件被正确关闭
                # with open(file_path, 'rb') as file:
                self.files = [('file', (filename, open(file_path, 'rb')))]
            else:
                print(f"File {filename} does not exist at {file_path}")
        else:
            print("No file specified for upload.")

    # defined http get method
    def get(self):
        """
        defined get method
        :return:
        """
        try:
            response = requests.get(url=self.url, headers=self.headers, params=self.params, timeout=float(timeout))
            # response.raise_for_status()
            return response
        except TimeoutError:
            self.logger.error("Time out!")
            return None

    def post(self):
        """
        defined post method
        :return:
        """
        try:
            response = requests.post(url=self.url, headers=self.headers, timeout=float(timeout))
            return response
        except TimeoutError:
            self.logger.error("Time out!")
            return None
    def post_form(self):
        """
        defined post method
        :return:
        """
        try:
            response = requests.post(url=self.url, headers=self.headers, params=self.params, data=self.data, timeout=float(timeout))
            # response.raise_for_status()
            return response
        except TimeoutError:
            self.logger.error("Time out!")
            return None

    # defined http post method
    # include upload file
    def post_file(self):
        """
        defined post method
        :return:
        """
        try:
            response = requests.post(url=self.url, headers=self.headers, data=self.data, files=self.files, timeout=float(timeout))
            return response
        except TimeoutError:
            self.logger.error("Time out!")
            return None

    # defined http post method
    # for json
    def post_json(self):
        """
        defined post method
        :return:
        """
        try:
            response = requests.post(url=self.url, headers=self.headers, json=self.data, timeout=float(timeout))
            return response
        except TimeoutError:
            self.logger.error("Time out!")
            return None

    def send_request(self, path_vars, params, data, file_name):
        """
        GET请求支持构建路径参数数据：url = https://api.example.com/user/{user_id}/order/{order_id} path_vars = {"user_id": 123, "order_id": 456}
        """
        content_type = ''
        request_method = ''

        if params != 'None' and params != '':
            self.set_params(params)

        if data != 'None' and data != '':
            self.set_data(data)

        # 判断url是否包含路径参数, 有则替换
        if path_vars is not None and '{' in self.url:
            self.url = self.url.format(**path_vars)

        # 如果请求有文件上传，则设置文件上传参数
        if file_name != 'None' and file_name != '':
            self.set_files(file_name)
            # self.headers = {'Cookie': self.headers['Cookie']}

        if self.headers['Content-Type'] == '' or self.headers['Content-Type'] is None:
            self.headers = {'Cookie': self.headers['Cookie']}
        else:
            content_type = str(self.headers['Content-Type']).lower()

        if self.method != '' and self.method is not None:
            request_method = self.method.lower()

        # 判断请求方法如果是post，且content_type为json，则调用post_json方法
        if request_method == 'post' and 'application/json' in content_type:
            # 将data转换为json格式,json格式数据在Excel内读进来的时候会将true 和 false 转换为True和False,这里需要替换回去才不会报错
            data = data.replace('True', 'true').replace('False', 'false')
            self.set_data(json.loads(data))
            response = self.post_json()

        # 判断请求方法如果是post，且content_type为form，则调用post_form方法
        elif request_method == 'post' and 'application/x-www-form-urlencoded' in content_type:
            response = self.post_form()

        # 判断请求方法如果是post，且content_type为multipart/form-data，则调用post_file方法
        # elif request_method == 'post' and 'multipart/form-data' in content_type:
        elif request_method == 'post' and file_name != 'None' and content_type == '':
            response = self.post_file()

        # 判断请求方法如果是post，则调用post方法
        elif request_method == 'post':
            response = self.post()

        # 判断请求方法如果是get，则调用get方法
        elif request_method == 'get':
            response = self.get()
        else:
            print("Invalid request method")
            return None
        return response

if __name__ == "__main__":
    print("ConfigHTTP")
