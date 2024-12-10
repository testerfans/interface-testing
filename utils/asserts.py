import difflib
import unittest
import json
import re


class AssertionHandler:
    def __init__(self, test_case):

        self.test_case = test_case
        self.assert_status = "PASS"
        self.test = 'test dev'

    def fun_assert(self, response:str, asserts:str):
        """
        根据指定的断言类型对响应进行检查，并记录执行结果。
        :param response: 接口响应
        :param asserts: 断言字符串
        :return: 成功返回 "PASS"，失败返回 "FAILED"
        """

        # 预处理 asserts：去除多余空格并规范符号
        asserts = self._normalize_asserts(asserts)

        # 将 asserts 字符串分解为单独的断言
        for assertion in asserts.split('\n'):
            if not assertion.strip():
                continue

            # 提取断言类型和内容
            assert_type, assert_content = assertion.split(':', 1)
            assert_type = assert_type.strip()
            assert_type = assert_type.upper()
            assert_content = assert_content.strip()

            # 根据 assert_type 匹配相似的断言类型
            # matched_type = self._assert_type_similarity(assert_type)
            if assert_type:
                try:
                    # 根据断言类型进行处理
                    if assert_type == "assertEqual".upper():
                        self.assert_equal(response, assert_content)
                    elif assert_type == "assertNotEqual".upper():
                        self.assert_not_equal(response, assert_content)
                    elif assert_type == "assertAlmostEqual".upper():
                        self.assert_almost_equal(response, assert_content)
                    elif assert_type == "assertNotAlmostEqual".upper():
                        self.assert_not_almost_equal(response, assert_content)
                    elif assert_type == "assertSequenceEqual".upper():
                        self.assert_sequence_equal(response, assert_content)
                    elif assert_type == "assertListEqual".upper():
                        self.assert_list_equal(response, assert_content)
                    elif assert_type == "assertTupleEqual".upper():
                        self.assert_tuple_equal(response, assert_content)
                    elif assert_type == "assertSetEqual".upper():
                        self.assert_set_equal(response, assert_content)
                    elif assert_type == "assertIn".upper():
                        self.assert_in(response, assert_content)
                    elif assert_type == "assertNotIn".upper():
                        self.assert_not_in(response, assert_content)
                    elif assert_type == "assertIs".upper():
                        self.assert_is(response, assert_content)
                    elif assert_type == "assertIsNot".upper():
                        self.assert_is_not(response, assert_content)
                    elif assert_type == "assertDictEqual".upper():
                        self.assert_dict_equal(response, assert_content)
                    elif assert_type == "assertCountEqual".upper():
                        self.assert_count_equal(response, assert_content)
                    elif assert_type == "assertMultiLineEqual".upper():
                        self.assert_multi_line_equal(response, assert_content)
                    elif assert_type == "assertLess".upper():
                        self.assert_less(response, assert_content)
                    elif assert_type == "assertLessEqual".upper():
                        self.assert_less_equal(response, assert_content)
                    elif assert_type == "assertGreater".upper():
                        self.assert_greater(response, assert_content)
                    elif assert_type == "assertGreaterEqual".upper():
                        self.assert_greater_equal(response, assert_content)
                    elif assert_type == "assertIsNone".upper():
                        self.assert_is_none(response, assert_content)
                    elif assert_type == "assertIsNotNone".upper():
                        self.assert_is_not_none(response, assert_content)
                    elif assert_type == "assertIsInstance".upper():
                        self.assert_is_instance(response, assert_content)
                    elif assert_type == "assertNotIsInstance".upper():
                        self.assert_not_is_instance(response, assert_content)
                    elif assert_type == "assertRaisesRegex".upper():
                        self.assert_raises_regex(response, assert_content)
                    elif assert_type == "assertWarnsRegex".upper():
                        self.assert_warns_regex(response, assert_content)
                    elif assert_type == "assertRegex".upper():
                        self.assert_regex(response, assert_content)
                    elif assert_type == "assertNotRegex".upper():
                        self.assert_not_regex(response, assert_content)
                    else:
                        self.assert_status = "FAILED"
                        raise ValueError(f"不支持的断言类型: {assert_type}")
                except Exception as e:
                    self.assert_status = "FAILED"
                    raise e
            else:
                self.assert_status = "FAILED"
                raise ValueError(f"未知断言类型: {assert_type}")

    # 定义具体的断言方法
    # 示例：assertEqual(response, '$.data.id=1')
    def assert_equal(self, response, content):
        path, expected_value = content.split('=')

        # 当 path 为空时，直接比较 response 和 expected_value
        if path == '$':
            actual_value = str(response)
        else:
            # 如果是 JSON 格式，尝试获取路径值
            try:
                actual_value = self.get_json_value(response, path)
            except (json.JSONDecodeError, KeyError):
                # 如果解析 JSON 出错或路径不存在，直接用 response 进行比对
                actual_value = response

        # 处理 expected_value 类型,对期望值进行类型转换
        if isinstance(actual_value, int):
            expected_value = int(expected_value)
        elif isinstance(actual_value, float):
            expected_value = float(expected_value)
        elif isinstance(actual_value, bool):
            expected_value = expected_value.lower() == 'true'  # 将字符串 'true' 转换为布尔值 True，'false' 转换为 False
        elif isinstance(actual_value, list):
            expected_value = json.loads(expected_value)  # 如果是列表或字典类型，从字符串转换为对应的 Python 对象
        elif isinstance(actual_value, dict):
            expected_value = json.loads(expected_value)  # 将 JSON 字符串转换为字典

        # 执行断言
        self.test_case.assertEqual(actual_value, expected_value)

    def assert_not_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        if isinstance(actual_value, int):
            expected_value = int(expected_value)
        self.test_case.assertNotEqual(actual_value, expected_value)

    def assert_almost_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertAlmostEqual(actual_value, float(expected_value))

    def assert_not_almost_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertNotAlmostEqual(actual_value, float(expected_value))

    def assert_sequence_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        expected_list = eval(expected_value)  # 预期值应为有效的 Python 列表
        self.test_case.assertSequenceEqual(actual_value, expected_list)

    def assert_list_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        expected_list = eval(expected_value)  # 预期值应为有效的 Python 列表
        self.test_case.assertListEqual(actual_value, expected_list)

    def assert_tuple_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        expected_tuple = eval(expected_value)  # 预期值应为有效的 Python 元组
        self.test_case.assertTupleEqual(actual_value, expected_tuple)

    def assert_set_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        expected_set = eval(expected_value)  # 预期值应为有效的 Python 集合
        self.test_case.assertSetEqual(actual_value, expected_set)

    def assert_in(self, response, content):
        item = content.strip()
        response_str = str(response)
        self.test_case.assertIn(item, response_str)

    def assert_not_in(self, response, content):
        item = content.strip()
        response_str = str(response)
        self.test_case.assertNotIn(item, response_str)

    def assert_is(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertIs(actual_value, expected_value)

    def assert_is_not(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertIsNot(actual_value, expected_value)

    def assert_dict_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        expected_dict = eval(expected_value)  # 预期值应为有效的 Python 字典
        self.test_case.assertDictEqual(actual_value, expected_dict)

    def assert_count_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        expected_count = eval(expected_value)  # 预期值应为有效的 Python 列表或集合
        self.test_case.assertCountEqual(actual_value, expected_count)

    def assert_multi_line_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertMultiLineEqual(actual_value, expected_value)

    def assert_less(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertLess(actual_value, float(expected_value))

    def assert_less_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertLessEqual(actual_value, float(expected_value))

    def assert_greater(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertGreater(actual_value, float(expected_value))

    def assert_greater_equal(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertGreaterEqual(actual_value, float(expected_value))

    def assert_is_none(self, response, content):
        path = content.strip()
        actual_value = self.get_json_value(response, path)
        self.test_case.assertIsNone(actual_value)

    def assert_is_not_none(self, response, content):
        path = content.strip()
        actual_value = self.get_json_value(response, path)
        self.test_case.assertIsNotNone(actual_value)

    def assert_is_instance(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertIsInstance(actual_value, eval(expected_value))

    def assert_not_is_instance(self, response, content):
        path, expected_value = content.split('=')
        actual_value = self.get_json_value(response, path)
        self.test_case.assertNotIsInstance(actual_value, eval(expected_value))

    def assert_raises_regex(self, response, content):
        # 处理该断言需要使用上下文管理器
        with self.test_case.assertRaisesRegex(Exception, content):
            eval(content)  # 此处执行可能引发异常的代码

    def assert_warns_regex(self, response, content):
        with self.test_case.assertRaises(Warning):
            eval(content)  # 此处执行可能引发警告的代码

    def assert_regex(self, response, content):
        path, expected_regex = content.split('=')
        actual_value = self.get_json_value(response, path)
        # 转换实际值为字符串，确保类型兼容性
        if not isinstance(actual_value, str):
            actual_value = str(actual_value)
        self.test_case.assertRegex(actual_value, expected_regex)

    def assert_not_regex(self, response, content):
        path, unexpected_regex = content.split('=')
        actual_value = self.get_json_value(response, path)
        # 转换实际值为字符串，确保类型兼容性
        if not isinstance(actual_value, str):
            actual_value = str(actual_value)
        self.test_case.assertNotRegex(actual_value, unexpected_regex)

    def _normalize_asserts(self, asserts):
        # 处理中英文符号及格式：确保所有冒号、等号及比较符号都是英文字符
        # asserts = asserts.replace("：", ":")
        # 去除断言前后多余的空格
        asserts = "\n".join([assertion.strip() for assertion in asserts.split("\n")])
        return asserts

    def _normalize_value(self,value):
        # 替换中文冒号和英文冒号
        value = value.replace('：', ':').replace(':', ':', 1)
        # 替换中文逗号和英文逗号
        value = value.replace('，', ',').replace(',', ',')
        # 替换其他特殊符号，如果需要的话
        value = re.sub(r'[“”‘’]', '"', value)  # 替换中文引号
        # 可以继续添加更多替换规则
        return value.strip()  # 去掉首尾空格

    def _assert_type_similarity(self, assert_type, threshold=1):
        # 获取相似的断言类型
        standard_assert_types = [
            "assertEqual", "assertNotEqual", "assertAlmostEqual", "assertNotAlmostEqual",
            "assertSequenceEqual", "assertListEqual", "assertTupleEqual", "assertSetEqual",
            "assertIn", "assertNotIn", "assertIs", "assertIsNot", "assertDictEqual",
            "assertCountEqual", "assertMultiLineEqual", "assertLess", "assertLessEqual",
            "assertGreater", "assertGreaterEqual", "assertIsNone", "assertIsNotNone",
            "assertIsInstance", "assertNotIsInstance", "assertRaisesRegex", "assertWarnsRegex",
            "assertRegex", "assertNotRegex"
        ]

        for standard_type in standard_assert_types:
            similarity = difflib.SequenceMatcher(None, assert_type.lower(), standard_type.lower()).ratio()
            if similarity >= threshold:  # 相似度阈值为 80%
                return standard_type
        return None

    # def get_json_value(self, json_data, jsonpath_expr):
    #     """
    #     根据 JSONPath 表达式从 JSON 数据中提取值，支持 [*] 获取所有结果并去重。
    #     """
    #     # 如果 json_data 是字符串类型，尝试将其转换为字典
    #     if isinstance(json_data, str):
    #         try:
    #             json_data = json.loads(json_data)
    #         except json.JSONDecodeError:
    #             return None  # 如果无法解析为 JSON，则返回 None
    #
    #     # 解析 JSONPath 表达式并提取对应值
    #     keys = jsonpath_expr.replace('$.', '').split('.')
    #     values = [json_data]  # 初始化为一个包含 json_data 的列表，用于处理多值情况
    #
    #     for key in keys:
    #         temp_values = []  # 临时列表，用于存储本层解析后的值
    #         for value in values:
    #             if key == '*':  # 处理 [*] 的情况
    #                 if isinstance(value, list):
    #                     temp_values.extend(value)  # 将列表中的所有元素展开添加到临时列表
    #             else:
    #                 array_match = re.match(r'(\w+)\[(\*|\d+)\]', key)  # 匹配数组语法
    #                 if array_match:
    #                     array_name = array_match.group(1)
    #                     index = array_match.group(2)
    #                     if isinstance(value, dict) and array_name in value:
    #                         array_value = value[array_name]
    #                         if isinstance(array_value, list):
    #                             if index == '*':  # 匹配所有数组元素
    #                                 temp_values.extend(array_value)
    #                             elif index.isdigit() and 0 <= int(index) < len(array_value):  # 匹配具体索引
    #                                 temp_values.append(array_value[int(index)])
    #                         else:
    #                             return None
    #                 else:  # 处理普通键
    #                     if isinstance(value, dict) and key in value:
    #                         temp_values.append(value[key])
    #         values = temp_values  # 更新 values，进入下一层解析
    #
    #     # 去重并返回结果
    #     unique_values = list(set(values))  # 去重
    #     return unique_values[0] if len(unique_values) == 1 else unique_values

    def get_json_value(self, json_data, jsonpath_expr):
        """
        根据 JSONPath 表达式从 JSON 数据中提取值，支持 [*] 获取所有结果并去重。
        当指定的 key 不存在时，返回 None，而非空列表。
        """
        import json
        import re

        # 如果 json_data 是字符串类型，尝试将其转换为字典
        if isinstance(json_data, str):
            try:
                json_data = json.loads(json_data)
            except json.JSONDecodeError:
                return None  # 如果无法解析为 JSON，则返回 None

        # 解析 JSONPath 表达式并提取对应值
        keys = jsonpath_expr.replace('$.', '').split('.')
        values = [json_data]  # 初始化为一个包含 json_data 的列表，用于处理多值情况

        for key in keys:
            temp_values = []  # 临时列表，用于存储本层解析后的值
            for value in values:
                if key == '*':  # 处理 [*] 的情况
                    if isinstance(value, list):
                        temp_values.extend(value)  # 将列表中的所有元素展开添加到临时列表
                else:
                    array_match = re.match(r'(\w+)\[(\*|\d+)\]', key)  # 匹配数组语法
                    if array_match:
                        array_name = array_match.group(1)
                        index = array_match.group(2)
                        if isinstance(value, dict) and array_name in value:
                            array_value = value[array_name]
                            if isinstance(array_value, list):
                                if index == '*':  # 匹配所有数组元素
                                    temp_values.extend(array_value)
                                elif index.isdigit() and 0 <= int(index) < len(array_value):  # 匹配具体索引
                                    temp_values.append(array_value[int(index)])
                            else:
                                return None
                    else:  # 处理普通键
                        if isinstance(value, dict) and key in value:
                            temp_values.append(value[key])
            if not temp_values:  # 如果本次解析没有匹配到任何值，说明 key 不存在
                return None
            values = temp_values  # 更新 values，进入下一层解析

        # 检查 values 中元素类型，执行去重逻辑
        try:
            # 去重仅适用于可哈希类型的元素
            unique_values = list(set(v for v in values if isinstance(v, (int, float, str, tuple))))
            # 将不可哈希类型的元素添加到结果中（不去重）
            unique_values.extend(v for v in values if not isinstance(v, (int, float, str, tuple)))
        except TypeError:
            # 如果无法去重，直接返回原始列表
            unique_values = values

        # 返回结果
        return unique_values[0] if len(unique_values) == 1 else unique_values


# 示例测试用例
class MyTestCase(unittest.TestCase):
    def test_example_1(self):
        response_data = {
            "status": 200,
            "message": "operation successful",
            "data": {
                "user": [
                    {
                        "id": 12345,
                        "name": "Alice",
                        "roles": ["admin", "user"],
                        "profile": {
                            "age": 30,
                            "hobbies": ["reading", "cycling"],
                            "location": {"country": "USA", "state": "California"}
                        },
                        "tags": {"tag1": "A", "tag2": "B", "tag3": "C"},
                        "balance": 2000.00000001,
                        "threshold": 1000.0,
                        "list_value": [5, 10, 15],
                        "tuple_value": (1, 2, 3),
                        "set_value": {1, 2, 3},
                        "history": None,
                    },
                    {
                        "id": 67890,
                        "name": "Bob",
                        "roles": ["user"],
                        "profile": {
                            "age": 28,
                            "hobbies": ["traveling", "photography"],
                            "location": {"country": "Canada", "state": "Ontario"}
                        },
                        "tags": {"tag1": "D", "tag2": "E", "tag3": "F"},
                        "balance": 500.75,
                        "threshold": 300.0,
                        "list_value": [20, 25, 30],
                        "tuple_value": (4, 5, 6),
                        "set_value": {4, 5, 6},
                        "history": None,
                    }
                ],
                "success": True,
            }
        }

        # 更新后的 asserts 字符串示例：
        asserts = """
        assertEqual:$.status=200
        assertEqual:$.data.user[0].roles[0]=admin
        assertNotEqual:$.message=failed
        assertSequenceEqual:$.data.user[0].roles=['admin', 'user']
        assertListEqual:$.data.user[0].roles=['admin', 'user']
        assertTupleEqual:$.data.user[0].tuple_value=(1, 2, 3)
        assertSetEqual:$.data.user[0].set_value={1, 2, 3}
        assertIn:operation successful
        assertNotIn:error
        assertDictEqual:$.data.user[0].tags={'tag1': 'A', 'tag2': 'B', 'tag3': 'C'}
        assertCountEqual:$.data.user[0].tags={'tag1': 'A', 'tag2': 'B', 'tag3': 'C'}
        assertMultiLineEqual:$.data.user[0].name=Alice
        assertLess:$.data.user[0].profile.age=40
        assertLessEqual:$.data.user[0].profile.age=30
        assertGreater:$.data.user[0].profile.age=20
        assertGreaterEqual:$.data.user[0].profile.age=30
        assertIsNone:$.data.user[0].history
        assertIsNotNone:$.data.user[0].id
        assertIsInstance:$.data.user[0].id=int
        assertNotIsInstance:$.data.user[0].id=str
        """
        # assertAlmostEqual:$.data.user[0].balance=2000.00000000111
        # assertNotAlmostEqual:$.data.user[0].balance=2000.00000000111
        # assertIs:$.data.success=True
        # assertIsNot:$.data.success=False

        handler = AssertionHandler(self)
        handler.fun_assert(response_data, asserts)

    def test_example_2(self):
        response_data = {
            "status": 200,
            "message": "operation successful",
            "data": {
                "user": {
                    "id": 12345,
                    "name": "Alice",
                    "roles": ["admin", "user"],
                    "profile": {
                        "age": 30,
                        "hobbies": ["reading", "cycling"],
                        "location": {"country": "USA", "state": "California"}
                    },
                    "tags": {"tag1": "A", "tag2": "B", "tag3": "C"},
                    "balance": 2000.00000001,
                    "threshold": 1000.0,
                    "list_value": [5, 10, 15],
                    "tuple_value": (1, 2, 3),
                    "set_value": {1, 2, 3},
                    "history": None,
                },
                "success": True,
            }
        }

        # 更新后的 asserts 字符串示例：
        asserts = """
                assertEqual:$.status=200
                assertEqual:$.data.user.roles[0]=admin    
                assertNotEqual:$.message=failed  
                assertSequenceEqual:$.data.user.roles=['admin', 'user']
                assertListEqual:$.data.user.roles=['admin', 'user']  
                assertTupleEqual:$.data.user.tuple_value=(1, 2, 3)  
                assertSetEqual:$.data.user.set_value={1, 2, 3}  
                assertIn:operation successful  
                assertNotIn:error  
                assertDictEqual:$.data.user.tags={'tag1': 'A', 'tag2': 'B', 'tag3': 'C'}  
                assertCountEqual:$.data.user.tags={'tag1': 'A', 'tag2': 'B', 'tag3': 'C'}  
                assertMultiLineEqual:$.data.user.name=Alice  
                assertLess:$.data.user.profile.age=40 
                assertLessEqual:$.data.user.profile.age=30  
                assertGreater:$.data.user.profile.age=20
                assertGreaterEqual:$.data.user.profile.age=30  
                assertIsNone:$.data.user.history  
                assertIsNotNone:$.data.user.id  
                assertIsInstance:$.data.user.id=int  
                assertNotIsInstance:$.data.user.id=str
                assertIs:$.data.success=True
                assertIsNot:$.data.success=False
                assertAlmostEqual:$.data.user.balance=2000.0
                assertNotAlmostEqual:$.data.user.balance=2000.0
                """

        handler = AssertionHandler(self)
        handler.fun_assert(response_data, asserts)

    def test_example_3(self):
        response_data = """
            <link rel="canonical" href="https://blog.csdn.net/care5752/article/details/104476355">
        """

        asserts = """\
        assertIn:104476355
        """
        handler = AssertionHandler(self)
        handler.fun_assert(response_data, asserts)

    def test_example_4(self):
        response_data = {"code":0,"data":{},"message":"SUCCESS","time":1728370905214}

        # 更新后的 asserts 字符串示例：
        asserts = """
        assertIn:SUCCESS
        assertEqual:$.code=0
        assertEqual:$.message=SUCCESS
        assertRegex:$.time=^\\d+$
        """
        handler = AssertionHandler(self)
        handler.fun_assert(response_data, asserts)

if __name__ == "__main__":
    unittest.main()
    # 对开发分支进行测试
