"""作业 3:单词测验体检 + 说明书

起点是第 4 课单词测验的参考实现。它已经拆好了函数,但体检还能查出三处:
① 一个 docstring 都没有;② run_quiz 一个人干两件事(出题循环 + 结算打印);
③ 词库数据和函数混在一起,找不到"数据在哪"。
任务:体检 → 补 docstring → 抽出 show_result() → 把数据归到一起。行为不变。

运行:uv run python exercises/05_refactor/homework_checkup_quiz.py
预期效果(和第 4 课一样;题目顺序随机,下面是一次全对的实录):
    欢迎来到单词测验!一共 5 个单词,开始!

    ----- 第 1 题 -----
    「苹果」的英文是?apple
    ✅ 答对了!

    ----- 第 2 题 -----
    「狗」的英文是?dog
    ✅ 答对了!

    ----- 第 3 题 -----
    「太阳」的英文是?sun
    ✅ 答对了!

    ----- 第 4 题 -----
    「书」的英文是?book
    ✅ 答对了!

    ----- 第 5 题 -----
    「水」的英文是?water
    ✅ 答对了!

    ===== 🏁 闯关结算 =====
    答对 5 / 5 题,得分 100 分
    🏆 太棒了!
讲义:lessons/05_review_camp.md 环节 ①(体检)· 环节 ③(docstring)
"""

import random

# ===== 起点:第 4 课的参考实现 =====
word_bank = [
    {"en": "apple", "cn": "苹果"},
    {"en": "dog", "cn": "狗"},
    {"en": "book", "cn": "书"},
    {"en": "sun", "cn": "太阳"},
    {"en": "water", "cn": "水"},
]


def normalize(text):
    return text.strip().lower()


def ask_one(item):
    answer = input(f"「{item['cn']}」的英文是?")
    if normalize(answer) == item["en"]:
        print("✅ 答对了!")
        return True
    else:
        print(f"❌ 答错了,正确答案是:{item['en']}")
        return False


def grade(correct, total):
    score = correct * 100 // total
    if score >= 90:
        comment = "🏆 太棒了!"
    elif score >= 60:
        comment = "👍 不错,继续加油!"
    else:
        comment = "💪 再接再厉!"
    return score, comment


def run_quiz(words):
    random.shuffle(words)
    correct = 0
    print(f"欢迎来到单词测验!一共 {len(words)} 个单词,开始!")

    for i in range(len(words)):
        item = words[i]
        print(f"\n----- 第 {i + 1} 题 -----")
        if ask_one(item):
            correct += 1

    print("\n===== 🏁 闯关结算 =====")              # 体检 ③:这 4 行是"结算",不是"出题"
    score, comment = grade(correct, len(words))
    print(f"答对 {correct} / {len(words)} 题,得分 {score} 分")
    print(comment)


run_quiz(word_bank)

# ===== 重构步骤(每步做完都运行,输出必须和第 4 课一样) =====
# TODO: 1 给四个函数各补一句 docstring(进什么、出什么),help(grade) 看一眼
# TODO: 2 抽 show_result(correct, total):把结算那 4 行搬进去;run_quiz 最后一行改成调用它
# TODO: 3 数据归拢:把 word_bank 挪到所有函数下面、run_quiz(word_bank) 的上面,
#       加一行注释"# ===== 数据 =====";函数区上面加"# ===== 函数 ====="
# 挑战:体检一下 ask_one——它既打印又 return bool,能不能拆成"判对错"和"打印"两个函数?
#       拆完再想想:拆得越细越好吗?(提示:看主程序读起来是更清楚还是更啰嗦)
