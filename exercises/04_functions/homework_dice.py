"""作业 2:掷骰子函数

想掷几次就掷几次:输入次数,程序掷出每次的点数,汇报最大、最小和总点数。
三个函数各管一摊:roll 掷一个 / roll_many 掷一串 / stats 算统计。

运行:uv run python exercises/04_functions/homework_dice.py
预期效果(点数随机,每次不同):
    掷几次?3
    掷出了:[2, 6, 1]
    最大 6 点,最小 1 点,一共 9 点
讲义:lessons/04_word_quiz.md 环节 ②(默认参数)· 环节 ④(tuple 解包)
"""

import random

# TODO: 写 roll(sides=6):return random.randint(1, sides)
#   (默认 6 面骰;调用 roll(20) 就是掷 20 面骰)
# TODO: 写 roll_many(n, sides=6):建空列表,for i in range(n) 每次 append 一次 roll(sides)
#   最后 return 这个列表
# TODO: 写 stats(rolls):一次交回三样 return max(rolls), min(rolls), sum(rolls)
#   (第 3 课的统计三件套)
# TODO: 主程序:input 读次数转 int;rolls = roll_many(n);打印 "掷出了:{rolls}"
#   用 biggest, smallest, total = stats(rolls) 解包,打印
#   "最大 x 点,最小 y 点,一共 z 点"
# 挑战:只掷一次时 stats 也能正常工作吗?试试 n = 1,想想为什么(提示:列表里只有一个数)
