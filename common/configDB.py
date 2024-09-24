import pymysql
import readConfig as readConfig

# 从配置文件读取数据库配置信息
localReadConfig = readConfig.ReadConfig()


class MySQLDatabase:
    def __init__(self):
        """
        Initialize the MySQLDatabase class with connection parameters.
        """
        self.host = localReadConfig.get_db("host")
        self.user = localReadConfig.get_db("username")
        self.password = localReadConfig.get_db("password")
        self.port = int(localReadConfig.get_db("port"))  # 将端口转换为整数
        self.config = {
            "host": self.host,
            "user": self.user,
            "password": self.password,
            "port": self.port,
            "charset": "utf8mb4",
        }
        self.connection = None
        self.cursor = None

    def connect(self, db_name: str):
        """
        Establish a connection to the MySQL database.

        :param db_name: The name of the database to connect to
        """
        try:
            # 更新数据库名到配置中
            self.config["database"] = db_name
            self.connection = pymysql.connect(**self.config)
            self.cursor = self.connection.cursor()
            print(f"Connected to database: {db_name}")
        except pymysql.MySQLError as e:
            print(f"Error connecting to MySQL database: {e}")

    def disconnect(self):
        """
        Close the database connection.
        """
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
            print("Disconnected from the database.")

    def execute_sql(self, db_name: str, sql: str):
        """
        Execute a SQL query on the specified database.

        :param db_name: The name of the database to execute the SQL on
        :param sql: The SQL query to execute
        :return: The result of the query (if SELECT), or None for other operations
        """
        try:
            # 连接指定的数据库
            self.connect(db_name)

            # 执行 SQL 语句
            self.cursor.execute(sql)

            # 如果是查询操作，获取查询结果
            if sql.strip().lower().startswith("select"):
                result = self.cursor.fetchall()
                return result
            else:
                # 对于 INSERT、UPDATE、DELETE 等操作，提交更改
                self.connection.commit()
                print("SQL execution successful.")
                return None
        except pymysql.MySQLError as e:
            print(f"Error executing SQL: {e}")
            self.connection.rollback()  # 在发生错误时回滚
        finally:
            # 断开连接
            self.disconnect()


# 使用示例
if __name__ == "__main__":
    db = MySQLDatabase()

    # 执行 SELECT 查询
    select_sql = f'select relation ,name,phone from t_employee_family  where employee_id = 20028'
    result = db.execute_sql("db_organization", select_sql)
    if result:
        for row in result:
            print(row)

    # 执行 INSERT 操作
    # insert_sql = "INSERT INTO users (name, age) VALUES ('Alice', 30)"
    # insert_sql = f'update t_resume_collect set status=1 where id={id}'
    # db.execute_sql("db_organization", insert_sql)
