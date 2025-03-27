import requests
import read_config
from utils.log import MyLog as Log
import json
import os
import re

log = Log.get_log()
logger = log.get_logger()
config = read_config.ReadConfig()
pro_dir = read_config.pro_dir
timeout = 10


def replace_placeholder(data, **kwargs):
    """
    如果 data 包含 {key} 形式的占位符，则用 kwargs 中对应的值进行替换
    :param data: 要处理的字符串
    :param kwargs: 要替换的键值对
    :return: 替换后的字符串
    """
    # 检查 kwargs 是否为空
    if data:
        if not kwargs:
            # print("没有传入任何替换参数")
            return data  # 没有参数时直接返回原始数据

        # 使用正则表达式确保只替换 {} 中的内容
        placeholder_pattern = re.compile(r'\{(\w+)\}')

        # 定义替换函数，确保只替换 kwargs 中有的占位符
        def replace_match(match):
            placeholder = match.group(1)  # 获取占位符名
            if placeholder in kwargs:
                return str(kwargs[placeholder])  # 如果占位符在 kwargs 中，则替换
            else:
                # print(f"占位符 {placeholder} 没有对应的值，未能替换")
                return match.group(0)  # 未找到匹配的占位符，保持原样

        # 使用 sub 方法替换字符串中的占位符
        formatted_data = placeholder_pattern.sub(replace_match, data)
        return formatted_data


class RequestControl:

    def __init__(self, method, uri, headers, request_type, request_content, host=config.get_http("baseurl"), **kwargs):
        self.scheme = config.get_http("scheme")
        if "system" in kwargs:
            self.system_url_config = kwargs['system']
            self.host = config.get_http(self.system_url_config)
        else:
            self.host = host
        self.admin_host = config.get_admin("baseurl")
        self.admin_scheme = config.get_admin("scheme")
        self.port = config.get_http("port")
        self.timeout = config.get_http("timeout")

        self.method = method
        self.headers = headers
        self.uri = uri
        self.request_type = request_type
        self.request_content = request_content
        self.response = None
        self.url = None
        self.files = {}

    def set_url(self, uri):
        """
        根据uri拼接url, 如：/api/v1/user/1
        """
        if uri.startswith('/'):
            self.url = self.scheme+'://'+self.host + uri
        else:
            self.url = self.scheme+'://'+self.host+'/' + uri

    def set_admin_url(self, uri):
        """
        设置admin的url
        """
        if uri.startswith('/'):
            self.url = self.admin_scheme + '://' + self.admin_host+ uri
        else:
            self.url = self.admin_scheme + '://' + self.admin_host+'/' + uri

    def set_file(self, filename):
        if filename:
            # 构建文件路径
            file_path = os.path.join(pro_dir, 'files', 'upload', filename)

            # 检查文件是否存在
            if os.path.exists(file_path):
                self.files['file'] = (filename, open(file_path, 'rb'))
            else:
                print(f"File {filename} does not exist at {file_path}")
        else:
            print("No file specified for upload.")

    def close_file(self):
        """
        关闭所有已打开的文件资源
        """
        file = self.file['file']
        file.close()
        file.clear()

    def send_request(self):
        """
        根据不同的请求参数调用不同的请求方法
        """
        if self.request_type is None or self.request_type == '':
            self.response = self.request_type_for_none()
        elif self.request_type == 'params':
            self.response = self.request_type_for_params()
        elif self.request_type == 'path_vars':
            self.response = self.request_type_for_path_vars()
        elif self.request_type == 'json':
            self.response = self.request_type_for_json()
        elif self.request_type == 'data':
            self.response = self.request_type_for_data()
        elif self.request_type == 'file':
            self.set_file(self.request_content)
            self.response = self.request_type_for_file()
            # self.close_file()
        elif self.request_type == 'export': # TODO:方法未完全实现
            self.response = self.request_type_for_file()
        else:
            print("Invalid request type")
            return None
        return self.response

    def request_type_for_none(self):
        # 没有设置请求参数，直接发送请求
        self.set_url(self.uri)

        res = requests.request(
            method=self.method,
            url=self.url,
            data=None,
            headers=self.headers,
            params=None,
            timeout=timeout
        )
        return res

    def request_type_for_params(self):
        self.set_url(self.uri)

        res = requests.request(
            method=self.method,
            url=self.url,
            data=None,
            headers=self.headers,
            params=self.request_content,
            timeout=timeout
        )
        return res

    def request_type_for_path_vars(self):   # TODO:目前还未遇到有路径参数的请求
        self.set_url(self.uri)
        # 判断url是否包含路径参数, 有则替换
        request_content = json.loads(self.request_content)
        if '{' in self.url:
            self.url = self.url.format(**request_content)
        res = requests.request(
            method=self.method,
            url=self.url,
            data=None,
            headers=self.headers,
            params=None,
            timeout=timeout
        )
        return res

    def request_type_for_json(self):
        self.set_url(self.uri)
        res = requests.request(
            method=self.method,
            url=self.url,
            data=None,
            headers=self.headers,
            json=json.loads(self.request_content),
            timeout=timeout
        )
        return res

    def request_type_for_file(self): # TODO:目前还未实现文件上传的请求，文件请求上传报错
        self.set_url(self.uri)
        res = requests.request(
            method=self.method,
            url=self.url,
            headers=self.headers,
            data=None,
            files=self.files,
            timeout=timeout
        )
        return res

    def request_type_for_data(self):
        if 'login' in self.uri:
            self.set_admin_url(self.uri)
        else:
            self.set_url(self.uri)

        res = requests.request(
            method=self.method,
            url=self.url,
            data=self.request_content,
            headers=self.headers,
            timeout=timeout
        )
        return res

    # def request_type_for_export(self):
    #    TODO
