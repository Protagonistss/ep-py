"""作业 3:口算小 quiz

程序随机出 3 道两位数加法题,你来答,最后结算。
和课堂项目一样的"出题 → 判分 → 结算"套路,但题目是现场生成的。

运行:uv run python exercises/04_functions/homework_mini_quiz.py
预期效果(题目随机,每次不同):
    ----- 口算小测验,一共 3 题 -----
    ----- 第 1 题 -----
    47 + 36 = 83
    ✅ 答对了!
    ----- 第 2 题 -----
    12 + 90 = 100
    ❌ 答错了,正确答案是:102
    ----- 第 3 题 -----
    25 + 61 = 86
    ✅ 答对了!
    答对 2 / 3 题
讲义:lessons/04_word_quiz.md 环节 ④(tuple)· 环节 ⑥(自顶向下)
"""

import random

# TODO: 写 make_question():用 random.randint(10, 99) 生成两个两位数 a、b
#   一次交回题目文本和答案:return f"{a} + {b}", a + b
# TODO: 写 ask(question, answer):input(f"{question} = ") 读答案并转 int
#   答对打印 ✅ 并 return True;答错打印 ❌ 和正确答案,return False
# TODO: 主程序:打印标题;for i in range(3) 里:
#   question, answer = make_question()  ← 解包
#   打印 "----- 第 n 题 -----";ask 返回 True 就 correct += 1
#   最后打印 "答对 x / 3 题"
# 挑战:make_question 随机出加法或减法(random.choice(["+", "-"])),减法要保证不算出负数
