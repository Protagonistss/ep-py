"""作业 1:重构猜数字——先重构,再加功能

起点是第 2 课的猜数字(基础版)。任务分两个阶段:
阶段 A 重构:拆成 ask_guess / give_hint / play_one_round 三个函数 + 最下面一行启动,行为不变;
阶段 B 加功能:重构完之后再加"限次"(最多 7 次机会,每次提示还剩几次,用完判负)——
              体会"先重构、后加功能"有多顺。

运行:uv run python exercises/05_refactor/homework_refactor_guess.py
预期效果(阶段 A 完成后,和第 2 课一模一样;答案是随机的):
    我想好了一个 1~100 的整数,猜猜看!
    请输入你猜的数字:50
    猜大了!
    请输入你猜的数字:25
    猜小了!
    请输入你猜的数字:37
    🎉 猜对了!你一共用了 3 次
讲义:lessons/05_review_camp.md 环节 ②(小步重构)· 环节 ③(docstring)
"""

import random

# ===== 起点:第 2 课的基础版(先跑一遍,把测试输入记在纸上:50, 25, 37 ...) =====
answer = random.randint(1, 100)   # 电脑随机出题
count = 0                         # 记录猜了几次

print("我想好了一个 1~100 的整数,猜猜看!")

while True:
    guess = int(input("请输入你猜的数字:"))   # input 返回字符串,必须转 int
    count += 1

    if guess > answer:
        print("猜大了!")
    elif guess < answer:
        print("猜小了!")
    else:
        print(f"🎉 猜对了!你一共用了 {count} 次")
        break                    # 猜对了才能走到这,跳出循环

# ===== 阶段 A:重构(一次抽一个,抽完运行;输出必须和拆之前一样) =====
# TODO: A1 抽 ask_guess():return int(input(...))
# TODO: A2 抽 give_hint(guess, answer, count):打印提示;猜对了 return True,否则 return False
# TODO: A3 抽 play_one_round():出题 → 循环:ask_guess → count += 1 → give_hint 为 True 就 return
# TODO: A4 最下面一行 play_one_round() 启动;给三个函数各写一句 docstring;用 help() 看一眼

# ===== 阶段 B:加功能(重构完了再加,只动 play_one_round) =====
# TODO: 顶部加 MAX_TRIES = 7(全大写 = 定好不再改,第 2 课密码锁的 PASSWORD 同款);
#       每次猜错提示"还剩 x 次机会",用完判负并公布答案——魔法数字 7 只许出现一次
# 挑战:阶段 B 之后再重构一次:把"问再来一局"也装进函数,主程序变成"玩一局 → 问 → 不玩就退"
