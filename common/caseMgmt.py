import time
import random
from functools import wraps
from unittest import skip


def filter(priority_filter):
    def decorator(test_func):
        @wraps(test_func)
        def wrapper(self, *args, **kwargs):
            case_name = args[0]
            priority = args[1].upper()  # 将当前测试用例的优先级转换为大写

            # 如果 priority_filter 为空，则执行所有测试用例
            if priority_filter != '' and priority not in priority_filter:
                self.skipTest(f"Skipped test {case_name} due to priority filter.")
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

# 示例用法
@retry(retries=3)
@delay(min_delay=100, max_delay=200)
def test_function():
    print("Executing function...")
    # 在这里引发异常以测试重试
    raise ValueError("An error occurred!")

if __name__ == "__main__":
    try:
        test_function()
    except Exception as e:
        print(f"Function failed after retries: {e}")
