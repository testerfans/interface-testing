import re
import json
import requests
from readConfig import ReadConfig

localReadConfig = ReadConfig()

class DataDecryptor:
    def __init__(self):
        self.decrypt_url = localReadConfig.get_decorator('decrypt_url')  # 解密接口的URL

    def _decrypt_value(self, key):
        """请求解密接口，获取解密后的值"""
        try:
            response = requests.get(f"{self.decrypt_url}?key={key}")
            if response.status_code == 200:
                return response.json().get("data", "")
            else:
                print(f"解密失败: {response.status_code}, {response.text}")
                return ""
        except requests.RequestException as e:
            print(f"请求解密接口失败: {e}")
            return ""

    def replace_encrypted_values(self, data):
        """递归遍历字典，查找加密字段并替换"""
        if isinstance(data, dict):
            return {key: self.replace_encrypted_values(value) for key, value in data.items()}
        elif isinstance(data, list):
            return [self.replace_encrypted_values(item) for item in data]
        elif isinstance(data, str):
            # 使用正则表达式查找加密格式的数据
            encrypted_pattern = r"_--_(.*?)_--_(.*?)_--_"
            matches = re.findall(encrypted_pattern, data)
            for match in matches:
                key = match[0]  # 提取解密的key
                encrypted_part = match[1]  # 提取加密数据的占位符
                decrypted_value = self._decrypt_value(key)  # 解密得到明文
                if decrypted_value:
                    # 将密文替换为明文
                    data = data.replace(f"_--_{key}_--_{encrypted_part}_--_", decrypted_value)
            return data
        else:
            return data


# 示例用法
if __name__ == "__main__":
    # decrypt_url = "https://test-data-security.edianzu.cn/data/decry"
    decryptor = DataDecryptor()

    # 假设你获取到了一个接口返回的数据
    json_data = '''
    {
        "code": 0,
        "data": {
            "rows": [
                {
                    "companay": "_--_5wobZkmDP_--_杨芳芳*******_--_",
                    "realPhone": "_--_1KtGJo3TK_--_187******18_--_"
                }
            ]
        }
    }
    '''

    # 将JSON字符串解析为Python对象
    data = json.loads(json_data)

    # 递归替换加密数据为解密后的数据
    decrypted_data = decryptor.replace_encrypted_values(data)

    # 打印解密后的数据
    print(json.dumps(decrypted_data, ensure_ascii=False, indent=4))
