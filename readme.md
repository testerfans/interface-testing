# 使用说明

## 模板

### GET请求

### POST请求

### 断言

```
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
                    "balance": 1234.56,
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
        asserts = """\
        assertEqual:$.status=200  # 检查状态码是否为 200
        assertNotEqual:$.message=failed  # 检查 message 不等于 'failed'
        assertAlmostEqual:$.data.user.balance=1234.56  # 检查 balance 接近 1234.56
        assertNotAlmostEqual:$.data.user.balance=2000.0  # 检查 balance 不接近 2000.0
        assertSequenceEqual:$.data.user.roles=['admin', 'user']  # 检查 roles 顺序与预期相同
        assertListEqual:$.data.user.roles=['admin', 'user']  # 检查 roles 列表完全相同
        assertTupleEqual:$.data.user.tuple_value=(1, 2, 3)  # 检查 tuple_value 元组完全相同
        assertSetEqual:$.data.user.set_value={1, 2, 3}  # 检查 set_value 集合完全相同
        assertIn:operation successful  # 检查 response 中包含 'operation successful'
        assertNotIn:error  # 检查 response 中不包含 'error'
        assertIs:$.data.success=True  # 检查 success 为 True
        assertIsNot:$.data.success=False  # 检查 success 不为 False
        assertDictEqual:$.data.user.tags={'tag1': 'A', 'tag2': 'B', 'tag3': 'C'}  # 检查 tags 字典完全相同
        assertCountEqual:$.data.user.tags={'tag1': 'A', 'tag2': 'B', 'tag3': 'C'}  # 检查 tags 字典键值对数量相同
        assertMultiLineEqual:$.data.user.name=Alice  # 检查 name 字符串多行文本相同（适用于较长文本）
        assertLess:$.data.user.profile.age=40  # 检查 age 小于 40
        assertLessEqual:$.data.user.profile.age=30  # 检查 age 小于等于 30
        assertGreater:$.data.user.profile.age=20  # 检查 age 大于 20
        assertGreaterEqual:$.data.user.profile.age=30  # 检查 age 大于等于 30
        assertIsNone:$.data.user.history  # 检查 history 为 None
        assertIsNotNone:$.data.user.id  # 检查 id 不为 None
        assertIsInstance:$.data.user.id=int  # 检查 id 为 int 类型
        assertNotIsInstance:$.data.user.id=str  # 检查 id 不为 str 类型
```
