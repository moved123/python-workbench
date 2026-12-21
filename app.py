import streamlit as st
import math
import random
import time

st.set_page_config(page_title="Python 工作台", page_icon="🐍", layout="wide")

st.title("🐍 Python 工作台")
st.caption("Streamlit 实验 4 —— 集成语法速查、计算器、代码示例与小工具")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["🧮 计算器", "📝 代码示例", "🎲 随机工具", "📚 语法速查", "ℹ️ 关于"]
)

# ---------- Tab 1: 计算器 ----------
with tab1:
    st.subheader("简易四则运算")
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        a = st.number_input("数字 A", value=0.0)
    with col_b:
        op = st.selectbox("运算符", ["+", "-", "×", "÷", "取模", "幂"])
    with col_c:
        b = st.number_input("数字 B", value=0.0)

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "×":
        result = a * b
    elif op == "÷":
        result = "除数不能为 0" if b == 0 else a / b
    elif op == "取模":
        result = "除数不能为 0" if b == 0 else a % b
    else:
        result = a ** b

    st.metric("计算结果", str(result))

    st.divider()
    st.subheader("科学计算")
    sci = st.text_input("输入一个数字，选择函数", value="16")
    func = st.radio("函数", ["平方根", "对数 ln", "正弦(度)", "阶乘", "绝对值"], horizontal=True)
    try:
        x = float(sci)
        if func == "平方根":
            out = math.sqrt(x)
        elif func == "对数 ln":
            out = math.log(x)
        elif func == "正弦(度)":
            out = math.sin(math.radians(x))
        elif func == "阶乘":
            out = math.factorial(int(x))
        else:
            out = abs(x)
        st.success(f"{func}({x}) = {out}")
    except Exception as e:
        st.error(f"输入有误：{e}")

# ---------- Tab 2: 代码示例 ----------
with tab2:
    st.subheader("Python 常用代码片段")
    snippet = st.selectbox(
        "选择示例",
        ["斐波那契数列", "冒泡排序", "列表推导式", "字典统计词频", "读取文件模板"],
    )

    samples = {
        "斐波那契数列": """def fib(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

print(list(fib(10)))""",
        "冒泡排序": """def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print(bubble_sort([5, 2, 9, 1, 7]))""",
        "列表推导式": """nums = [1, 2, 3, 4, 5, 6]
squares = [x ** 2 for x in nums if x % 2 == 0]
print(squares)""",
        "字典统计词频": """words = ["apple", "banana", "apple", "orange", "banana", "apple"]
count = {}
for w in words:
    count[w] = count.get(w, 0) + 1
print(count)""",
        "读取文件模板": """with open("data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
for line in lines:
    print(line.strip())""",
    }

    code = samples[snippet]
    st.code(code, language="python")

    if st.button("▶ 运行斐波那契演示"):
        def fib(n):
            a, b = 0, 1
            for _ in range(n):
                yield a
                a, b = b, a + b
        st.write(list(fib(15)))

# ---------- Tab 3: 随机工具 ----------
with tab3:
    st.subheader("随机数 / 抽签 / 密码生成")
    col1, col2 = st.columns(2)
    with col1:
        low = st.number_input("最小值", value=1)
        high = st.number_input("最大值", value=100)
        cnt = st.slider("生成个数", 1, 20, 5)
        if st.button("🎲 生成随机数"):
            nums = [random.randint(int(low), int(high)) for _ in range(cnt)]
            st.write(nums)
    with col2:
        names = st.text_area("抽签名单（每行一个）", "张三\n李四\n王五\n赵六")
        if st.button("🎯 抽一个"):
            lst = [x.strip() for x in names.splitlines() if x.strip()]
            st.success(random.choice(lst) if lst else "名单为空")

    st.divider()
    pwd_len = st.slider("密码长度", 6, 32, 12)
    if st.button("🔑 生成随机密码"):
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
        pwd = "".join(random.choice(chars) for _ in range(pwd_len))
        st.code(pwd)

# ---------- Tab 4: 语法速查 ----------
with tab4:
    st.subheader("Python 基础语法速查表")
    cheat = {
        "变量与类型": "x = 10  # int\ns = \"hi\"  # str\nf = 3.14  # float\nb = True  # bool",
        "条件判断": "if x > 0:\n    print(\"正数\")\nelif x == 0:\n    print(\"零\")\nelse:\n    print(\"负数\")",
        "循环": "for i in range(5):\n    print(i)\n\nwhile n > 0:\n    n -= 1",
        "函数": "def add(a, b=0):\n    return a + b",
        "列表": "lst = [1, 2, 3]\nlst.append(4)\nlst[0]\nlst[1:3]",
        "元组 / 集合": "t = (1, 2, 3)\ns = {1, 2, 2, 3}  # 去重",
        "字典": "d = {\"name\": \"Tom\", \"age\": 18}\nd[\"name\"]\nd.keys()",
        "异常处理": "try:\n    1 / 0\nexcept ZeroDivisionError:\n    print(\"除零\")\nfinally:\n    print(\"结束\")",
    }
    for k, v in cheat.items():
        with st.expander(k):
            st.code(v, language="python")

# ---------- Tab 5: 关于 ----------
with tab5:
    st.subheader("关于本应用")
    st.write("""
- **框架**：Streamlit
- **部署**：GitHub → Streamlit Community Cloud
- **功能**：计算器、代码示例、随机工具、语法速查
- **作者**：学生实验 4
""")
    if st.button("✨ 打个招呼"):
        with st.spinner("加载中..."):
            time.sleep(0.5)
        st.balloons()
        st.success("Hello, Python!")
