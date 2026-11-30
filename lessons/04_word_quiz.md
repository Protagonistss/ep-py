# 第 4 课:单词测验闯关——把代码装进函数

> **时长**:90 分钟
> **前置作业**:完成[第 3 课](03_todo_list.md)作业(三选二);重点回顾待办清单里"标完成"和"删除"两段几乎一样的编号检查——本课就从它说起
> **下课时目标**:每个同学都能独立做出"抽题 → 判分 → 结算"的单词测验,并且说得出:参数、返回值、作用域各解决什么问题

<!--
讲义编写体例(供维护者,不展示给学员):
1. 每个新知识点按「是什么 → 为什么需要 → 怎么用 → 动手试」展开,不停留在"照着敲"
2. 概念统一用「概念卡」呈现:是什么 / 为什么需要 / 特性
3. 每个环节纯讲授 ≤ 5 分钟,讲练 1:1
4. 报错是教学素材:每个环节至少安排一次"故意写错"
-->

---

## 课前检查(5 min)

```bash
git pull                                            # 拉到最新课程文件
uv run python exercises/03_containers/todo_list.py  # 第 3 课项目还能跑
```

> 忘了怎么运行/提交的同学,翻第 3 课讲义末尾和 [init_env.md](../init_env.md) 第 6 节。

---

## 环节 ①:同一件事别写第二遍——函数登场(15 min)

### 从一个麻烦说起

第 3 课的待办清单跑起来了,但回头看代码,"标完成"和"删除"两个分支里各有一段一模一样的东西:

```python
elif choice == "3":
    n = int(input("把第几条标成完成?(输编号)"))
    if 1 <= n <= len(todos):
        todos[n - 1]["done"] = True
        print(f"🎉 完成一项:{todos[n - 1]['task']}")
    else:
        print(f"⚠️ 没有第 {n} 条,现在一共 {len(todos)} 条")     # ← 这一行

elif choice == "4":
    n = int(input("删除第几条?(输编号)"))
    if 1 <= n <= len(todos):
        removed = todos.pop(n - 1)
        print(f"已删除:{removed['task']}")
    else:
        print(f"⚠️ 没有第 {n} 条,现在一共 {len(todos)} 条")     # ← 和上面一模一样
```

想把提示改成"编号要在 1 到 x 之间"?改两处。想给输编号加个防手滑?又是两处。第 2 课说过:**重复的活不能靠复制粘贴——改一处忘三处**。当时用循环消灭了重复的**行**,今天用**函数(function)**消灭重复的**段**。

函数就是:给一段代码起个名字,以后喊名字就执行:

```python
def print_menu():                               # def = define(定义):给下面这段代码起名
    print("\n===== 🐥 待办清单 =====")           # 缩进块 = 函数的身体
    print("[1] 添加 [2] 查看 [3] 标完成 [4] 删除 [q] 退出")

print_menu()      # 调用(call):喊名字 + 括号 → 身体跑一遍
print_menu()      # 想用几次喊几次
```

> 📘 **概念卡 · 函数**
>
> **是什么**:`def 名字():` + 缩进块,把一段代码**打包并起名**;`名字()` 调用时,身体从头跑一遍。
>
> **为什么需要**:同一段逻辑写第二遍,就该装进函数——改一处,到处生效;而且给了一段代码一个**名字**,读代码像读目录:`print_menu()`、`ask_one()`,一眼知道在干嘛。
>
> **特性**:
> - 定义只是"登记",**不执行**;调用才执行
> - 名字规则和变量一样(小写字母 + 下划线),最好是个动词:`print_menu`、`ask_one`
> - **先定义,后调用**:Python 从上往下读,读到调用时必须已经认识这个名字

**故意写错 1**(本课第一个沉默 bug):

```python
print_menu        # ❌ 没括号
```

运行:什么也没打印,也没报错。想看真相,`print(print_menu)`——打印出 `<function print_menu at 0x000001E3A3CB8680>`(一串地址,每次不同)。**没括号只是"提到"这个函数,加上括号才是"执行"它。**

**故意写错 2**(顺序反了):

```python
say_hi()          # 先调用

def say_hi():     # 后定义
    print("你好!")
```

真实报错:

```
NameError: name 'say_hi' is not defined
```

Python 从上往下读,读到 `say_hi()` 时还不认识它。规矩:**函数写上头,启动的那一行写最下面**——待会儿的项目就是这么排的。

**动手试(欢迎横幅)**:写 `print_banner()`,打印三行:`===== 欢迎来到我的程序 =====`、`作者:你的名字`、一行分隔线。①调用两次;②把调用挪到 `def` 上面,看报什么错;③改回来,再把括号去掉,看它怎么沉默。

---

## 环节 ②:参数——同一个函数,喂不同的料(10 min)

### 从一个麻烦说起

`print_menu` 每次打印一模一样,但待办清单那句提醒每次都不同:`n` 和 `len(todos)` 是变的。把"会变的东西"做成**参数(parameter)**——定义时占位、调用时填值:

```python
def warn_invalid(n, total):                 # 括号里的 n、total 是参数:占位的名字
    print(f"⚠️ 没有第 {n} 条,现在一共 {total} 条")

warn_invalid(5, 2)                          # 位置参数:按顺序对号入座 → n=5, total=2
warn_invalid(n=5, total=2)                  # 关键字参数:指名道姓
warn_invalid(total=2, n=5)                  # 指名道姓了,顺序就无所谓
```

待办清单里两处 `else` 都换成一句 `warn_invalid(n, len(todos))`——以后改提示,只改一处。

有的参数可以让调用者"不喂也有默认值":

```python
def greet(name, greeting="你好"):           # greeting 有默认值
    print(f"{greeting},{name}!")

greet("小明")                              # 你好,小明!(greeting 没喂,用默认值)
greet("小明", "晚上好")                    # 晚上好,小明!
greet(greeting="早上好", name="小红")       # 早上好,小红!
```

> 📘 **概念卡 · 参数**
>
> **是什么**:定义时括号里的名字是**参数**(占位符);调用时括号里给的值是**实参**(真材实料),按位置对号入座,或者用 `名字=值` 指名道姓。
>
> **为什么需要**:同一套逻辑要处理不同的数据——不同的编号、不同的体温、不同的词库。参数就是函数的**进料口**:料从这儿进,函数才不用依赖外面碰巧有的变量。
>
> **特性**:
> - 位置参数按顺序;关键字参数 `total=2` 指名道姓,可以不按顺序
> - 默认参数 `greeting="你好"`:不喂就用默认值;**有默认值的必须排在没默认值的后面**
> - 报错里的 `argument` 就是"调用时喂进去的值"

**故意写错**(数一数参数):

```python
warn_invalid(5)      # ❌ 少喂一个
```

真实报错:

```
TypeError: warn_invalid() missing 1 required positional argument: 'total'
```

读报错:`missing` = 缺了,`'total'` = 缺的是谁。反过来多喂一个,Python 会说 `takes 2 positional arguments but 3 were given`——要 2 个,给了 3 个。

默认参数的位置也有规矩:

```python
def greet(greeting="你好", name):      # ❌ 有默认值的排在了没默认值的前面
```

真实报错:

```
SyntaxError: parameter without a default follows parameter with a default
```

这回 Python 直接不让你定义——它不知道 `greet("小明")` 里的"小明"该给谁。

**动手试(体温提醒)**:写 `fever_alert(temp, threshold=37.3)`:`temp >= threshold` 打印 `⚠️ 发烧了`,否则打印 `体温正常`。用三种方式调用:只喂 `temp`;喂 `temp` 和 `threshold`;全部用关键字参数并把顺序换过来。

---

## 环节 ③:return——让函数把活交回来(15 min)

### 从一个麻烦说起

现在的函数会"干活"了(打印),但干完的**结果拿不出来**:

```python
def add(a, b):
    print(a + b)             # 只是"给人看"

result = add(3, 5)           # 屏幕上打印了 8
print(result)                # 可是 result 是……
```

```
8
None
```

`None` 是什么?**函数没写 `return`,Python 默认让它返回 `None`**——"什么也没有"。要让结果能被程序接着用,得用 `return` 交回来:

```python
def add(a, b):
    return a + b             # return:把结果交还给调用者

result = add(3, 5)
print(result)                # 8
print(result * 2)            # 16 —— 结果能继续算!
```

> 📘 **概念卡 · return 与 None**
>
> **是什么**:`return 值` 把结果交还给调用者,并且**立刻结束函数**;函数不写 `return`,默认返回 `None`。
>
> **为什么需要**:`print` 只是"给人看",`return` 才是"给程序用"——返回值能存进变量、继续计算、当 `if` 的条件。一个"是不是发烧"的函数必须把 `True/False` 交出来,不然 `if` 拿什么判断?
>
> **特性**:
> - 执行到 `return` 函数立刻结束,后面的代码不再执行
> - 可以 `return` 任何东西:数字、字符串、bool、列表……
> - `None` 是独立的一种类型(`type(None)` 是 `NoneType`),它既不是 `0` 也不是 `False`(`None == False` 是 `False`),是"没有值"的唯一成员
> - `print(结果)` 看到 `None`,是最重要的线索:**你的函数忘了 return**

**故意写错**(新手最常踩、最难自查的一个):

```python
def double(x):
    print(x * 2)          # ❌ 想返回结果,手一滑写成了 print

n = double(21)            # 屏幕打印 42,看起来挺对
print(n + 1)              # ❌ 然后这里炸了
```

```
42
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

读报错三步:`NoneType` → 某个函数忘了 `return` → 翻 `double`,把 `print` 改成 `return`。记住这条经验,值 10 分钟调试时间:**报错里出现 NoneType,先查 return。**

`return` 的脾气——执行到就走人:

```python
def check(temp):
    print("开始检查")
    if temp >= 37.3:
        return "发烧"
    print("没发烧")
    return "正常"

print(check(38.6))     # 打印:开始检查 / 发烧        ← return 之后的 print("没发烧") 没跑
print(check(36.5))     # 打印:开始检查 / 没发烧 / 正常
```

**动手试(奇偶判断器 · 函数版)**:写 `is_even(n)`,`n % 2 == 0` 时 `return True`,否则 `return False`。外面写 `if is_even(18):` 打印"偶数",`else` 打印"奇数"。然后**故意把两个 `return` 都改成 `print`**,运行——程序把 18 判成了什么?为什么?

---

## 环节 ④:两件顺手工具——tuple 多返回值 & 字符串方法(10 min)

### 工具 1:一次交回两样——tuple

闯关结算要同时给出"分数"和"评语",它俩是一起算出来的,分两次要太别扭。`return` 后面用逗号隔开,一次交回两样:

```python
def grade(correct, total):
    score = correct * 100 // total        # 第 1 课的 // 整除:要整数分
    if score >= 90:
        comment = "🏆 太棒了!"
    elif score >= 60:
        comment = "👍 不错,继续加油!"
    else:
        comment = "💪 再接再厉!"
    return score, comment                 # 逗号隔开,一次交回两样

score, comment = grade(3, 5)              # 解包:两个变量各接一个
print(score)                              # 60
print(comment)                            # 👍 不错,继续加油!
```

> 📘 **概念卡 · tuple**
>
> **是什么**:**元组(tuple)**——用逗号隔开捆成一包的几个值:`60, "👍 不错"`。函数 `return a, b` 交回来的就是一个 tuple;`x, y = func()` 叫**解包**,左边几个变量各接一个。
>
> **为什么需要**:有的结果天生是"一组"——分数和评语、最小值和最大值、题目和答案。打包交回,调用者一次接住。
>
> **特性**:
> - 解包时**左边变量个数要和右边值的个数一致**
> - tuple 像"不可变的列表"——创建后不能改元素;现在只需会"打包、解包",深入的后课随用随讲

**故意写错**(三个盒子接两样东西):

```python
score, comment, extra = grade(3, 5)       # ❌
```

真实报错:

```
ValueError: not enough values to unpack (expected 3, got 2)
```

`expected 3, got 2`:你要 3 个,我只交回 2 个。反过来一个盒子接两样,会得到 `too many values to unpack (expected 2)`。左右个数对齐就好。

### 工具 2:字符串方法——判卷前先"规范化"

玩家输入 `  Apple ` 或 `APPLE`,拿去和词库里的 `apple` 比较,当然是 `False`。第 3 课列表有 `.append()`、`.pop()` 这些**方法**,字符串也有:

```python
answer = "  Apple "
print(answer.strip())             # Apple        去掉两头空格
print(answer.lower())             #   apple      全变小写(两头的空格还在)
print(answer.upper())             #   APPLE      全变大写
print(answer.strip().lower())     # apple        链式:从左往右一个接一个
print(answer)                     #   Apple      ⚠️ 原字符串纹丝不动!
```

> ⚠️ 字符串方法**不改原字符串,而是交回一个新字符串**——所以要接住:`answer = answer.strip().lower()`。

**动手试(两个小函数)**:①写 `normalize(text)`,返回 `text.strip().lower()`;测试 `normalize("  HeLLo ")` 应得到 `hello`。②写 `min_max(numbers)`,返回 `(最小值, 最大值)`(第 3 课的 `min` / `max` 正好派上用场);外面用 `lo, hi = min_max([36.5, 37.0, 36.8])` 解包并打印。

---

## 环节 ⑤:作用域——每个函数各管各的变量(10 min)

### 从一个麻烦说起

```python
score = 0

def add_bonus():
    score += 10          # ❌ 想给外面的 score 加分

add_bonus()
```

真实报错(Python 3.11 及以上的措辞):

```
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

`UnboundLocal` = "局部变量还没绑上值"。奇怪,外面明明有 `score = 0`?——**Python 的规矩:函数里出现赋值(包括 `+=`)的名字,都算这个函数自己的局部变量**,哪怕外面有个同名的。于是函数里的 `score` 和外面的 `score` 是两个人,而里面这个还没赋值就被 `+=` 读了。

> 📘 **概念卡 · 作用域**
>
> **是什么**:**作用域(scope)** = 变量的生效范围。函数里面定义的变量是**局部变量**,只在函数内部存在,函数结束就消失;函数外面定义的是**全局变量**,所有函数都能**读**。
>
> **为什么需要**:有了边界,每个函数可以放心用自己的 `i`、`n`、`answer`,不怕和别处撞名——这是函数能"各管各的"的前提。
>
> **特性**:
> - 函数里**读**全局变量:可以
> - 函数里**赋值**同名变量 = 新建局部变量,**不是**改全局(上面报错的根源)
> - 参数也是局部变量:`def run_quiz(words)` 里的 `words` 只在函数里活

正确姿势——**参数进、return 出**:

```python
score = 0

def add_bonus(score):       # 从参数进来
    return score + 10       # 从 return 出去

score = add_bonus(score)    # 外面自己改:用返回值更新自己的变量
print(score)                # 10
```

读全局没问题:

```python
word_bank = ["apple", "dog"]

def show_count():
    print(f"词库里有 {len(word_bank)} 个词")    # 只读不写:没问题

show_count()
```

但项目里我们更愿意 `run_quiz(word_bank)` 把词库当参数**传进去**——函数不依赖外面碰巧有的名字,换个词库照样能用。

<details>
<summary>冷知识:真想改全局变量怎么办?</summary>

有个 `global` 关键字,写在函数第一行 `global score` 就能在函数里改全局变量。但它让数据流向变得难追踪——读代码的人得满世界找"谁改了它"。本课不用,"参数进、return 出"够用且更清楚。

</details>

### 顺手借两件魔盒

```python
import random

lunch = ["拉面", "饺子", "沙拉"]
print(random.choice(lunch))    # 随机抽一个(第 2 课 randint 的表亲)
random.shuffle(lunch)          # 原地打乱 lunch 本身
print(lunch)                   # 顺序变了(3 个选项太少,偶尔碰巧原样)
```

> ⚠️ `shuffle` 是**原地**打乱,它**不返回**新列表。写成 `lunch = random.shuffle(lunch)` 会把 `lunch` 变成 `None`——"NoneType 报错"家族又添一员。

**动手试(加分器)**:写 `bump(score, points=5)`,返回 `score + points`。外面 `score = 0`,连调三次 `score = bump(score)`,每次打印 `score`。再做"今天吃什么":把 3 个选项放进列表,`random.choice` 抽一个打印。

---

## 环节 ⑥:课堂项目——单词测验闯关(20 min)

### 先列清单,再填肉——自顶向下

拿到项目别急着写第一行。先想:它分几步?每步叫什么名字、进什么、出什么?

```
单词测验 = 词库 + 出题 → 判分 → 结算
  ├─ normalize(输入文本)         → 收拾整齐的文本
  ├─ ask_one(词条)               → True / False
  ├─ grade(对几题, 总几题)       → (分数, 评语)
  └─ run_quiz(词库)              → 主流程:循环出题、调 grade、打印结算
```

清单列好,每个函数**单独写、单独测**,最后在 `run_quiz` 里像搭积木一样拼起来。这叫**自顶向下(top-down)**:先看清整体,再钻细节。

打开模板 `exercises/04_functions/word_quiz.py`。词库沿用第 3 课的"列表装字典":

```python
word_bank = [
    {"en": "apple", "cn": "苹果"},
    {"en": "dog", "cn": "狗"},
    ...
]
```

**建议路线**:先把 `random.shuffle` 那行注掉(题目顺序固定,好对照),全部跑通后再放开。

**预期效果**(`shuffle` 注掉时的一次实录;放开后题目顺序每次不同):

```
欢迎来到单词测验!一共 5 个单词,开始!

----- 第 1 题 -----
「苹果」的英文是?  apple
✅ 答对了!

----- 第 2 题 -----
「狗」的英文是?Dog
✅ 答对了!

----- 第 3 题 -----
「书」的英文是?look
❌ 答错了,正确答案是:book

----- 第 4 题 -----
「太阳」的英文是?sun
✅ 答对了!

----- 第 5 题 -----
「水」的英文是?water
✅ 答对了!

===== 🏁 闯关结算 =====
答对 4 / 5 题,得分 80 分
👍 不错,继续加油!
```

第 1 题故意多敲了两个空格、第 2 题大写开头,都被 `normalize` 收拾干净了——这就是"判卷规范化"。

运行:

```bash
uv run python exercises/04_functions/word_quiz.py
```

<details>
<summary>📖 参考实现(先自己写,卡住 10 分钟再看)</summary>

```python
import random

word_bank = [
    {"en": "apple", "cn": "苹果"},
    {"en": "dog", "cn": "狗"},
    {"en": "book", "cn": "书"},
    {"en": "sun", "cn": "太阳"},
    {"en": "water", "cn": "水"},
]


def normalize(text):
    # 把玩家输入收拾整齐:去掉两头空格、统一小写
    return text.strip().lower()


def ask_one(item):
    # 出一道题(item 是一个词条字典),返回 True 答对 / False 答错
    answer = input(f"「{item['cn']}」的英文是?")
    if normalize(answer) == item["en"]:
        print("✅ 答对了!")
        return True
    else:
        print(f"❌ 答错了,正确答案是:{item['en']}")
        return False


def grade(correct, total):
    # 按答对题数算分数和评语,一次交回两样
    score = correct * 100 // total
    if score >= 90:
        comment = "🏆 太棒了!"
    elif score >= 60:
        comment = "👍 不错,继续加油!"
    else:
        comment = "💪 再接再厉!"
    return score, comment


def run_quiz(words):
    # 闯关主流程:打乱词库 → 逐题出题 → 结算
    random.shuffle(words)        # 魔盒:原地打乱,不用接返回值
    correct = 0
    print(f"欢迎来到单词测验!一共 {len(words)} 个单词,开始!")

    for i in range(len(words)):
        item = words[i]
        print(f"\n----- 第 {i + 1} 题 -----")      # 开头一个 \n:题与题之间空一行
        if ask_one(item):        # 直接拿返回的 True/False 当条件
            correct += 1

    print("\n===== 🏁 闯关结算 =====")
    score, comment = grade(correct, len(words))
    print(f"答对 {correct} / {len(words)} 题,得分 {score} 分")
    print(comment)


run_quiz(word_bank)      # 程序入口:一句话启动
```

</details>

**看参考实现时注意三件事**:

1. 启动程序的只有最下面一行 `run_quiz(word_bank)`——上面全是"登记",这一行才是"开工"
2. `if ask_one(item):` 直接拿函数返回的 `True/False` 当 `if` 的条件——这就是 `return` 的价值
3. `correct` 是 `run_quiz` 的局部变量,在它里面累加天经地义;换到别的函数里就看不见它了——作用域在保护你

**挑战(做完基础版再试)**:

1. **错题重做**:用一个列表 `wrong` 记下答错的词条,结算后再测一遍
2. **再来一局**:结算后问"再来一局?(y/n)",输 `y` 就再调一次 `run_quiz`(第 2 课的 `while True` + `break`)
3. **自己的词库**:换成你在背的单词(至少 10 个),每局只抽 5 题(提示:`shuffle` 之后 `for i in range(5)`)

> 常见翻车:① 调用忘括号 → 程序什么也没做(环节 ① 的沉默 bug);② `words = random.shuffle(words)` → `NoneType` 报错;③ `normalize` 里写了 `print` 没写 `return` → 每题都答错。

---

## 环节 ⑦:总结 + 作业(5 min)

**本课核心模型**(接着前三课往下长):

```
第 1 课:输入 → 处理 → 输出
第 2 课:处理会分岔(if)会打转(for / while)
第 3 课:数据装进容器(列表 · 字典 · 集合)
第 4 课:代码装进函数——
        参数  = 进料口(料从这儿进,函数不靠外面的变量过活)
        return = 出料口(结果交给程序继续用,print 只是给人看)
        作用域 = 每个函数各管各的作坊(里面赋值是局部变量,读全局可以、改全局靠 return 交回)
```

**本课概念清单**(能脱稿讲出大意就算掌握):

- def:定义只是登记,`名字()` 调用才执行;忘括号 = 沉默 bug;先定义后调用
- 参数:位置 / 关键字 / 默认值三种喂法;有默认值的排后面;少喂多喂都 `TypeError`
- return:把结果交给程序;执行到就结束函数;没写 return 返回 `None`;**报错见 NoneType,先查 return**
- tuple:`return a, b` 打包,`x, y = func()` 解包,个数要对齐;"不可变的列表"
- 字符串方法:`.strip()` `.lower()` `.upper()` 交回新字符串,原串不变——记得接住
- 作用域:函数里赋值 = 局部变量(连 `+=` 也算);读全局可以,改全局靠"参数进、return 出"
- `random.choice(列表)` 抽一个;`random.shuffle(列表)` 原地打乱,**别接返回值**
- 自顶向下:先列"函数清单"(名字 / 进 / 出),再逐个填肉

> 第 5 课的 Checkpoint 口试会问:**参数、返回值、作用域各解决什么问题?**——答案就在上面三张概念卡的"为什么需要"里。

**作业(三选二)**,模板在 `exercises/04_functions/` 下:

| 作业 | 文件 | 练习点 |
| ---- | ---- | ---- |
| 1. 温度转换器 · 函数版 | `homework_temp_function.py` | 把第 1 课作业改成函数:参数 + return + 默认参数 |
| 2. 掷骰子函数 | `homework_dice.py` | 默认参数 · 返回列表 · tuple 解包 · 第 3 课统计四件套 |
| 3. 口算小 quiz | `homework_mini_quiz.py` | 综合:tuple 交回题目和答案 · 判分函数 · 自顶向下 |

**提交方式**:

```bash
git add exercises/04_functions/
git commit -m "完成第 4 课作业"
git push
```

**预习**:下次课是**阶段实战营**——没有新语法,把猜数字和待办清单两个旧项目**用函数重构**。课前把这两个项目的代码找出来跑通,标一标:哪几段重复了、哪几段可以装进函数。

---

## 附录:本课常见报错速查表

| 报错 / 现象 | 常见原因 | 解决 |
| ----------- | -------- | ---- |
| `SyntaxError: expected ':'`(光标在 def 行尾) | `def xxx():` 忘了冒号 | 补冒号,身体缩进 4 格 |
| `NameError: name 'xxx' is not defined` | 调用写在了定义上面;或函数名拼错 | 函数写上头、启动写最下面;检查拼写 |
| 调用了函数却什么也没发生(不报错) | `print_menu` / `answer.strip` 忘了括号 | 括号 = 执行,没括号只是"提到"它 |
| `TypeError: xxx() missing 1 required positional argument: 'total'` | 调用时少喂参数 | 数一数定义里有几个参数 |
| `TypeError: xxx() takes 2 positional arguments but 3 were given` | 调用时多喂了参数 | 同上 |
| `SyntaxError: parameter without a default follows parameter with a default` | 有默认值的参数排在了没默认值的前面 | 把有默认值的挪到后面 |
| `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` | 函数里写了 `print` 没写 `return`,拿 `None` 去算 | 把 `print` 改成 `return` |
| `TypeError: 'NoneType' object is not subscriptable` / `object is not iterable` | `x = random.shuffle(x)` 或 `x = 列表.append(...)`——原地操作接了返回值 | 原地操作不要接返回值 |
| `ValueError: not enough values to unpack (expected 3, got 2)` / `too many values to unpack` | 解包的变量个数和交回的值个数不一致 | 左右个数对齐 |
| `UnboundLocalError: cannot access local variable 'x' where it is not associated with a value` | 在函数里给全局变量赋值或 `+=` | 改成"参数进、return 出",外面自己改 |
| `AttributeError: 'NoneType' object has no attribute 'strip'` | 前一个函数忘了 `return`,拿 `None` 当字符串用 | 先查 return |
