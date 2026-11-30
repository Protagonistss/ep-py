"""作业 2:成绩单统计

逐个输入这学期的各科成绩(输入一个负数表示结束),程序最后汇报
科目数、最高分、最低分、平均分,并打印从低到高排好序的成绩单。

运行:uv run python exercises/03_containers/homework_scores.py
预期效果:
    输入成绩(负数结束):88
    输入成绩(负数结束):95
    输入成绩(负数结束):72
    输入成绩(负数结束):-1
    ===== 成绩单 =====
    一共 3 门
    最高分:95
    最低分:72
    平均分:85.0
    从低到高:[72, 88, 95]
讲义:lessons/03_todo_list.md 环节 ④(max / min / sum / sorted)
"""

# TODO: 建一个空列表 scores
# TODO: while True 循环里:
#   - input 读成绩并用 int() 转成整数
#   - 小于 0 就 break(成绩不会是负数,正好拿负数当"结束"信号)
#   - 否则 append 进列表
# TODO: 打印统计,标题"===== 成绩单 ====="之后:
#   门数:len(scores)
#   最高 / 最低:max(scores) / min(scores)
#   平均分:sum(scores) / len(scores),用 :.1f 保留一位小数
#   排序:sorted(scores) 会给你一个排好序的新列表,直接打印
# 挑战:再数一数 90 分及以上有几门(遍历 + if + 计数器,都是老朋友了)
