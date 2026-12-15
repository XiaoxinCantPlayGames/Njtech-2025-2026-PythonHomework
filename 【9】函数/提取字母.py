# 按顺序提取输入文本中的字母，不计大小写，用列表输出

s=input()
s=s.lower()
lst=[]

for i in s:
    if i not in lst and i.isalpha():
        lst.append(i)
lst.sort()
print(lst)
