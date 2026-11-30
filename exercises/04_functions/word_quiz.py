"""课堂项目:单词测验闯关

从词库里随机出题考你英文单词,每题判对错,最后闯关结算(分数 + 评语)。
全部逻辑装进函数:normalize 收拾输入 / ask_one 出一道题 /
grade 算分 / run_quiz 主流程。

运行:uv run python exercises/04_functions/word_quiz.py
讲义:lessons/04_word_quiz.md 环节 ⑥
"""

import random

word_bank = [
    {"en": "apple", "cn": "苹果"},
    {"en": "dog", "cn": "狗"},
    {"en": "book", "cn": "书"},
    {"en": "sun", "cn": "太阳"},
    {"en": "water", "cn": "水"},
]

# 步骤 1:写 normalize(text):把输入收拾整齐(去两头空格 + 转小写),return 结果
#   (字符串方法 .strip() 和 .lower() 会交回一个新字符串,记得 return 出去)

# 步骤 2:写 ask_one(item):item 是一个词条字典
#   input 问「中文」的英文是? → 用 normalize 收拾答案 → 和 item["en"] 比较
#   对了打印 ✅ 并 return True;错了打印 ❌ 和正确答案,return False

# 步骤 3:写 grade(correct, total):score = correct * 100 // total
#   按分数给评语(>= 90 / >= 60 / 其他),最后 return score, comment(一次交回两样)

# 步骤 4:写 run_quiz(words):
#   random.shuffle(words) 打乱词库(魔盒:原地打乱,不要接返回值!
#   第一版可以先注掉这行,顺序固定好对照)
#   打印欢迎语;for i in range(len(words)) 逐题打印 "----- 第 n 题 -----" 并调 ask_one
#   ask_one 返回 True 就 correct += 1
#   最后打印结算标题,用 score, comment = grade(...) 接住,打印分数和评语

# 步骤 5:最下面写一行 run_quiz(word_bank) 启动程序(函数写上头,启动写最下面)

# 挑战 1:错题重做——用列表 wrong 记下答错的词条,结算后再测一遍
# 挑战 2:再来一局——结算后问"再来一局?(y/n)",输 y 就再调一次 run_quiz
# 挑战 3:换成自己在背的词库(至少 10 个词),每局只抽 5 题(shuffle 后 for i in range(5))
