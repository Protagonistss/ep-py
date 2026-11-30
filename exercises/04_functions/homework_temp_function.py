"""作业 1:温度转换器 · 函数版

把第 1 课的温度转换器改造成函数版:c_to_f 只管换算,fever_alert 只管提醒,
主程序只管输入输出。体会"一个函数只做一件事"。

运行:uv run python exercises/04_functions/homework_temp_function.py
预期效果:
    请输入体温(°C):38.6
    38.6°C = 101.5°F
    ⚠️ 发烧了,多喝水多休息
讲义:lessons/04_word_quiz.md 环节 ②(参数)· 环节 ③(return)
"""

# TODO: 写 c_to_f(c):摄氏度转华氏,公式 c * 9 / 5 + 32,return 结果
# TODO: 写 fever_alert(temp, threshold=37.3):
#   temp >= threshold → return "⚠️ 发烧了,多喝水多休息"
#   否则 → return "体温正常"
#   (注意是 return 不是 print:主程序拿到字符串后还要自己打印)
# TODO: 主程序:input 读体温并转 float;打印换算结果(两边都保留一位小数,第 1 课的 :.1f);
#   打印 fever_alert(c) 的返回值
# 挑战:再加一个反向换算 f_to_c(f);先问用户"摄氏转华氏(c)还是华氏转摄氏(f)?",
#       按回答调用不同的函数
