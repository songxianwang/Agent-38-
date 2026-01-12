# -*- coding: utf-8 -*-
# @Time     : 2026/1/10 21:20
# @Author   : 宋先旺
# @desc     : 学生成绩管理类
from typing import List

from model import Student
from 第一周.学生成绩管理系统.model import Student


class GradeManager:
    def __init__(self):
        # 列表存储学生数据（模拟数据库）
        self.students: List[Student] = []

    def add_student_record(self, student: Student) -> bool:
        """增加一条学生成绩"""
        for record in self.students:
            if record.id == student.id and record.course == student.course:
                print(f'[错误] 学号 {record.id} 的 {record.course} 成绩已经存在。')
                return False
        self.students.append(student)
        print(f"[流程] 成功添加 {student.id} - {student.name} - {student.course} - {student.score}")
        return True

    def delete_record(self, student_id: str, course: str) -> Student | bool:
        """删除学生成绩"""
        for record in self.students:
            if record.id == student_id and record.course == course:
                self.students.remove(record)
                print(f"[流程] 成功删除 {record.id} - {record.name} - {record.course} - {record.score}")
                return record
        print(f"[错误] 学生id {student_id} 不存在")
        return False

    def update_score(self, student_id: str, course: str, new_score: float) -> bool:
        """更新学生成绩"""
        for record in self.students:
            if record.id == student_id and record.course == course:
                record.score = new_score
                print(f"[流程] 成功更新 {record.id} - {record.name} - {record.course} - {record.score}")
                return True
        print(f"[错误] 学生id {student_id} - {course} 不存在")
        return False

    def get_all_records(self) -> List[Student]:
        """返回所有学生信息"""
        return self.students

    def query_by_id(self, student_id: str) -> list[Student]:
        return [s for s in self.students if s.id == student_id]

    def query_failing_student(self, score: float) -> list[Student]:
        return [s for s in self.students if s.score >= score]
