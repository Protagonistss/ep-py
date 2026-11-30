"""作业 3:单词收藏夹

把最近在背的英文单词一个个输进去(空行结束,手滑输重复了也没关系),
程序去重后打印收藏夹;然后可以反复查询单词在不在里面(空行结束查询)。

运行:uv run python exercises/03_containers/homework_words.py
预期效果:
    输入单词(空行结束):cat
    输入单词(空行结束):dog
    输入单词(空行结束):cat
    输入单词(空行结束):
    收藏了 3 个单词,去掉重复后剩 2 个:
    cat
    dog
    查一个单词(空行结束):cat
    ✅ cat 在收藏夹里
    查一个单词(空行结束):bird
    ❌ bird 还没收藏
    查一个单词(空行结束):
    再见!
讲义:lessons/03_todo_list.md 环节 ②(in 查找)· 环节 ④(集合去重)
"""

# TODO: 建空列表 words,循环 input 收单词(空行 break),全部 append 进去
# TODO: unique = set(words) 去重
#   打印"收藏了 x 个单词,去掉重复后剩 y 个"(x 是 len(words),y 是 len(unique))
#   逐行打印去重后的单词——提示:集合本身没顺序,直接打印顺序会飘,
#   套一层 for w in sorted(unique): 顺序就稳定了
# TODO: 再来一个循环查单词(空行结束):
#   - w in unique → 打印"✅ w 在收藏夹里"
#   - 否则 → 打印"❌ w 还没收藏"
# 挑战:给每个单词配上中文释义,改用字典存 {单词: 释义},收藏时一起收,
#       查询时把释义也打印出来
