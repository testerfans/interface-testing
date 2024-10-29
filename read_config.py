import os
import codecs
import configparser


pro_dir = os.path.split(os.path.realpath(__file__))[0]
run_config_file = os.path.join(pro_dir, "run.ini")


class ReadConfig:
    def __init__(self):
        fd_run = open(run_config_file, 'r', encoding='utf-8')
        data_run = fd_run.read()

        #  remove BOM
        if data_run[:3] == codecs.BOM_UTF8:
            data = data_run[3:]
            file = codecs.open(run_config_file, "w", encoding='utf-8')
            file.write(data)
            file.close()
        fd_run.close()

        self.cf_run = configparser.ConfigParser()
        self.cf_run.read(run_config_file, encoding='utf-8')
        self.env = self.cf_run.get("ENV", "env")
        self.priority = self.cf_run.get("PRIORITY", "priority")
        self.log_on_off = self.cf_run.get("LOG", "on_off")

        if self.env == "test":
            self.config_path = os.path.join(pro_dir, 'configs', "test_config.ini")
        if self.env == "pre":
            self.config_path = os.path.join(pro_dir, 'configs', "pre_config.ini")
        if self.env == "prod":
            self.config_path = os.path.join(pro_dir, 'configs', "prod_config.ini")

        fd = open(self.config_path, encoding='utf-8')
        data = fd.read()

        #  remove BOM
        if data[:3] == codecs.BOM_UTF8:
            data = data[3:]
            file = codecs.open(self.config_path, "w", encoding='utf-8')
            file.write(data)
            file.close()
        fd.close()

        self.cf = configparser.ConfigParser()
        self.cf.read(self.config_path, encoding='utf-8')

    def get_log_on_off(self):
        value = self.log_on_off
        if value == "":
            return 'on'
        if value not in ['on', 'off']:
            return 'on'
        return value

    def get_env(self):
        value = self.env
        return value

    def get_priority_filter(self):
        value = self.priority
        if value == "":
            return ''
        priority_filter = value.split(",")  # 分割字符串为列表
        priority_filter = [p.upper() for p in priority_filter]  # 转换为大写
        return priority_filter

    def get_email(self, name):
        value = self.cf.get("EMAIL", name)
        return value

    def get_http(self, name):
        value = self.cf.get("HTTP", name)
        return value

    def get_headers(self, name):
        value = self.cf.get("HEADERS", name)
        return value

    def set_headers(self, name, value):
        self.cf.set("HEADERS", name, value)
        with open(self.config_path, 'w+', encoding='utf-8') as f:
            self.cf.write(f)

    def get_url(self, name):
        value = self.cf.get("URL", name)
        return value

    def get_db(self, name):
        value = self.cf.get("DATABASE", name)
        return value

    def get_admin(self, name):
        value = self.cf.get("ADMIN", name)
        return value

    def get_dingding(self, name):
        value = self.cf.get("DINGDING", name)
        return value

    def get_decorator(self, name):
        value = self.cf.get("DECORATOR", name)
        return value

    def get_admin_url(self):
        host = self.get_admin("baseurl")
        scheme = self.get_admin("scheme")
        return f"{scheme}://{host}"

    def get_system_url(self):
       host = self.get_http("baseurl")
       scheme = self.get_http("scheme")
       return f"{scheme}://{host}"

    def get_system_account(self, name):
        value = self.cf.get("SYSTEMACCOUNT", name)
        return value
