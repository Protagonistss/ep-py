"""课堂项目:重构待办清单(阶段实战营)

下面是第 3 课待办清单的参考实现——能跑,但 50 行全挤在一个主循环里。
你的任务:把它拆成函数,**输出必须和拆之前一模一样**(重构不改行为)。
一次只抽一个函数,抽完立刻运行,用下面的测试输入逐行核对。

运行:uv run python exercises/05_refactor/refactor_todo.py
预期效果:和第 3 课 todo_list.py 完全相同(重构成功的唯一证据)
讲义:lessons/05_review_camp.md 环节 ⑤⑥
"""

# ---------- 测试输入(每抽一个函数就跑一遍,输出必须逐行一样) ----------
#   1 买菜 1 给猫铲屎 2 3 1 2 4 2 5 q
#   依次是:添加两条 → 查看 → 标完成第 1 条 → 查看 → 删第 2 条 → 输错选项 5 → 退出小结

# ===== 起点:第 3 课的原代码(先别动,跑一遍记住输出长什么样) =====
todos = []

while True:
    print("\n===== 🐥 待办清单 =====")                        # 体检 ⑥:没有一个函数,从头读到尾
    print("[1] 添加 [2] 查看 [3] 标完成 [4] 删除 [q] 退出")   # 体检 ②③:这段又长又管了好几件事
    choice = input("请选择:")

    if choice == "1":
        task = input("要做什么?")
        todos.append({"task": task, "done": False})
        print(f"🎉 已添加:{task}")

    elif choice == "2":
        if len(todos) == 0:
            print("还一条待办都没有,先添加一条吧")
        else:
            for i in range(len(todos)):
                t = todos[i]                       # 体检 ④:t 三天后还认得吗?
                mark = "☐"
                if t["done"]:
                    mark = "☑"
                print(f"{i + 1}. {mark} {t['task']}")

    elif choice == "3":
        n = int(input("把第几条标成完成?(输编号)"))       # 体检 ①:下面 5 行和"删除"分支几乎一样
        if 1 <= n <= len(todos):
            todos[n - 1]["done"] = True
            print(f"🎉 完成一项:{todos[n - 1]['task']}")
        else:
            print(f"⚠️ 没有第 {n} 条,现在一共 {len(todos)} 条")

    elif choice == "4":
        n = int(input("删除第几条?(输编号)"))             # 体检 ①:就是这里
        if 1 <= n <= len(todos):
            removed = todos.pop(n - 1)
            print(f"已删除:{removed['task']}")
        else:
            print(f"⚠️ 没有第 {n} 条,现在一共 {len(todos)} 条")

    elif choice == "q":
        done_count = 0
        for t in todos:
            if t["done"]:
                done_count += 1
        print(f"\n今日小结:一共 {len(todos)} 条,完成 {done_count} 条,还剩 {len(todos) - done_count} 条没做")
        print("再见!")
        break

    else:
        print("⚠️ 没有这个选项,请输入 1 / 2 / 3 / 4 / q")

# ===== 重构步骤(一次只做一步,做完就用测试输入跑一遍) =====
# 步骤 1:把打印菜单的两行抽成 show_menu(),主循环里换成调用
# 步骤 2:把"问编号 + 检查 + 提醒"抽成 ask_number(prompt, total):
#         合法就返回编号;不合法就打印提醒并返回 0(合法编号从 1 起,0 永远不合法)
#         两个分支里都改成:n = ask_number(...) → if n == 0: return
# 步骤 3:依次抽 add_todo(todos) / show_todos(todos) / mark_done(todos) /
#         delete_todo(todos) / show_summary(todos)——todos 当参数传进去,每抽一个运行一次
# 步骤 4:主循环只剩 show_menu → input → if/elif 分发 → q 退出;
#         给每个函数写一句 docstring(进什么、出什么),顺手把 t 改名成 item
#
# 挑战 1:重构完成后,再加"删除前确认(y/n)"——先重构、后加功能
# 挑战 2:把 ask_number 改成"不合法就反复问"(注意:这是改行为,不是重构!)
