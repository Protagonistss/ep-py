"""作业 2:重构密码锁

起点是第 2 课作业 3(密码锁)的一份完成版。任务:先体检,再拆成函数,行为不变。

运行:uv run python exercises/05_refactor/homework_refactor_lock.py
预期效果(重构前后完全一样):
    请输入密码:123
    密码错误,还剩 2 次机会
    请输入密码:321
    密码错误,还剩 1 次机会
    请输入密码:000
    已锁死,请 100 年后再试
讲义:lessons/05_review_camp.md 环节 ①(体检)· 环节 ②(小步重构)
"""

PASSWORD = "py2024"   # 变量名全大写 = "这个值定好了不再改"的约定写法

# ===== 起点:第 2 课作业的完成版 =====
chances = 3
opened = False

while chances > 0:                               # 体检 ③:这个循环同时管"问、判、扣机会、提示"
    guess = input("请输入密码:")
    if guess == PASSWORD:
        print("🔓 开锁成功")
        opened = True
        break
    chances -= 1
    if chances > 0:
        print(f"密码错误,还剩 {chances} 次机会")

if not opened:
    print("已锁死,请 100 年后再试")

# ===== 重构步骤 =====
# TODO: 先对照讲义环节 ① 的体检清单,在纸上写下 ≥2 条症状
# TODO: 抽 ask_password():return input(...)
# TODO: 抽 is_correct(guess):密码对了返回 True,否则 False
# TODO: 抽 try_unlock():最多 3 次机会的循环(3 抽成 MAX_CHANCES,全大写);
#       调 ask_password / is_correct;开锁成功 return True,机会用完 return False
# TODO: 主程序只剩:if not try_unlock(): 打印"已锁死"
# TODO: 给每个函数写一句 docstring
# 挑战:重构完再加功能——猜对时打印"用了 x 次才开"(需要 try_unlock 交回次数:
#       试试 return True, tries —— tuple 解包,第 4 课学过)
