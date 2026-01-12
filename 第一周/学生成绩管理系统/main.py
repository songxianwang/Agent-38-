# -*- coding: utf-8 -*-
# @Time     : 2026/1/10 21:21
# @Author   : 宋先旺
# @desc     : 功能实现
from model import Student
from manager import GradeManager

def main():
    # 1. 初始化管理器
    gm = GradeManager()

    # 2. 准备数据 (模拟录入)
    s1 = Student(id="1001", name="张三", age=20, course="Python基础", score=85)
    s2 = Student(id="1001", name="张三", age=20, course="数据结构", score=58)  # 第二课程
    s3 = Student(id="1002", name="李四", age=21, course="Python基础", score=92)

    print("--- 1. 测试添加 ---")
    gm.add_student_record(s1)
    gm.add_student_record(s2)
    gm.add_student_record(s3)

    # 测试重复添加
    gm.add_student_record(s1)

    print("\n--- 2. 测试查询 (查学号 1001) ---")
    results = gm.query_by_id("1001")
    for r in results:
        print(r)

    print("\n--- 3. 测试修改 (张三挂科，但补考过了) ---")
    gm.update_score(student_id="1001", course="数据结构", new_score=60)

    print("\n--- 4. 测试删除 (李四退学) ---")
    gm.delete_record(student_id="1002", course="Python基础")

    print("\n--- 5. 查看最终所有数据 ---")
    for r in gm.get_all_records():
        print(f"[{r.id}] {r.name}: {r.course} = {r.score}分")


if __name__ == "__main__":
    main()