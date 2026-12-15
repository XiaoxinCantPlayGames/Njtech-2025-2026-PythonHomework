#输入一串字符作为密码,密码只能由数字与字母组成。
#编写一个函数judge(password)，用来求出密码的强度level，并在主程序中测试该函数,输出对应密码强度。
#密码强度判断准则如下，满足其中一条，密码强度增加一级：
#①有数字;    ②有大写字母;    ③有小写字母;    ④位数不少于8位
#如输入测试密码：Abc12345，密码强度为4级
#   输入测试密码：abc123，密码强度为2级
#示例：
#输入：
#Abc123
#输出
#3


# 字符串方法
def f(password):
    level1, level2, level3, level4 = 0, 0, 0, 0 # 题目上的各要求初始化为0
    if len(password) >= 8: # 判断该密码长度不少于8位
        level4 = 1 
    for i in password: # 遍历每一个字符判断
        if i.isdecimal(): # 判断该字符是不是数字
            level1 = 1
        elif i.islower(): # 判断该字符是不是小写字母
            level2 = 1
        elif i.isupper(): # 判断该字符是不是大写字母
            level3 = 1
    result = level1+level2+level3+level4
    return result

# 集合
def f(password):
    result = 0
    if set(password).isdisjoint("1234567890") == False:  # 集合的内容isdisjoint()方法：判断密码中存不存在后面参数中的内容，下同
        result += 1
    if set(password).isdisjoint(set("qwertyuiopasdfghjklzxcvbnm")) == False:
        result += 1
    if set(password).isdisjoint(set("QWERTYUIOPASDFGHJKLZXCVBNM")) == False:
        result += 1
    if len(password) >= 8:
        result += 1
    return result

# ord()函数
def f(password):
    level1, level2, level3, level4 = 0, 0, 0, 0 # 题目上的各要求初始化为0
    if len(password) >= 8: # 判断该密码长度不少于8位
        level4 = 1 
    for i in password:
        if ord(i) in range(48,58): # 判断该字符是不是数字
            level1 = 1
        elif ord(i) in range(97,123): # 判断该字符是不是小写字母
            level2 = 1
        elif ord(i) in range(65,91): # 判断该字符是不是大写字母
            level3 = 1
    result = level1+level2+level3+level4
    return result


# 输入输出
level = eval(input())
print(f"密码强度{level}级")
