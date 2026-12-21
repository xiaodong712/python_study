#python3
with open("test.txt", "r") as file:
    content = file.read()
    print(content)
#文件会自动关闭

#同时打开多个文件
with open("input.txt", "r") as infile, open("output.txt", "w") as outfile:
    content = infile.read()
    outfile.write(content.upper())

#数据库连接
import sqlite3
with sqlite3.connect("database.db") as conn:
    cursor = conn.cursor()
    #先创建表（如果不存在）
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER
        )
    """)
    #表为空时插入测试数据
    if cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO users (name, age) VALUES (?, ?)",
            [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
        )
    cursor.execute("SELECT * FROM users")
    results = cursor.fetchall()
    for row in results:
        print(row)
#数据库会自动关闭

#线程锁
import threading
lock = threading.Lock()
with lock:
    #临界区代码
    print("这段代码线程是安全的")

#临时修改系统状态
import decimal
with decimal.localcontext() as ctx:
    ctx.prec = 42
    #执行高精度计算
#精度恢复原设置

#创建自定义上下文管理器
class Timer:
    def __enter__(self):
        import time
        self.start_time = time.time()
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.end_time = time.time()
        print(f"耗时: {self.end_time - self.start_time:.2f} 秒")
        return False
#使用示例
with Timer() as t:
    #执行一些耗时操作
    sum(range(1000000))

#使用contextlib模块
from contextlib import contextmanager
@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")

#使用示例
with tag("h1"):
    print("这是一个标题")
#输出:
# <h1>
# 这是一个标题
# </h1>
