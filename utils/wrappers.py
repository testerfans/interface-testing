import time
import random
from functools import wraps
from utils.data_decryptor import DataDecryptor

decryptor = DataDecryptor()
def filter(priority_filter):
    def decorator(test_func):
        @wraps(test_func)
        def wrapper(self, *args, **kwargs):
            case_name = args[0]
            priority = args[1].upper()  # 将当前测试用例的优先级转换为大写
            # 如果 priority_filter 为空，则执行所有测试用例
            if priority_filter != '' and priority not in priority_filter:
                self._skipped = True  # 标志该用例被跳过
                self.skipTest(f"跳过： {case_name} 因为设定优先级不匹配.")
            else:
                self._skipped = False  # 标志该用例未被跳过

            return test_func(self, *args, **kwargs)

        return wrapper

    return decorator

def retry(retries=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for _ in range(retries + 1):  # 加上初始执行
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
            raise last_exception  # 如果所有重试都失败，抛出最后一个异常
        return wrapper
    return decorator

def delay(min_delay=100, max_delay=200):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            time.sleep(random.uniform(min_delay / 1000, max_delay / 1000))  # 转换为秒
            return func(*args, **kwargs)
        return wrapper
    return decorator


# 定义解密装饰器
def decrypt_response(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        try:
            # 尝试获取 JSON 数据
            response_data = self.response.json()
            # 对 JSON 数据进行解密处理，并赋值给 self.info
            self.info = decryptor.replace_encrypted_values(response_data)
        except ValueError as e:
            # 如果解析失败，打印错误信息并处理其他格式的响应
            print(f"不是JSON数据: {e}")
            # 你可以选择如何处理非 JSON 格式的数据，这里以赋值为例
            self.info = decryptor.replace_encrypted_values(self.response.text)  # 或者根据需要进行其他处理

        return func(self, *args, **kwargs)

    return wrapper


# # 示例用法
# @retry(retries=3)
# @delay(min_delay=100, max_delay=200)
# def test_function():
#     print("Executing function...")
#     # 在这里引发异常以测试重试
#     raise ValueError("An error occurred!")


def skip_teardown_if_skipped(teardown_func):
    """
    装饰器：检查测试用例是否被跳过，如果被跳过则不执行 teardown
    """

    @wraps(teardown_func)
    def wrapper(self, *args, **kwargs):
        # 如果测试用例被跳过，则不执行 teardown
        if hasattr(self, '_skipped') and self._skipped:
            self.log.build_case_skipped(self.case_name, 'skipped')
            return  # 跳过清理操作

        # 正常执行 teardown 方法
        return teardown_func(self, *args, **kwargs)

    return wrapper


if __name__ == "__main__":
    try:
        test_function()
    except Exception as e:
        print(f"Function failed after retries: {e}")
