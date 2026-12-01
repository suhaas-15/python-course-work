# Type conersions
print ("type conventions")
print("1.Impecit Type conversion")
n1 = 10
n2 = 5.25
n3 = n1 + n2
print(n3)
print(type(n1), type(n2), type(n3))
print("----------")
print("2.Explicit Type conversion")
a, b = 10,4
c = a/b
print(c)
print("converting into integer")
print(int(2.9999999999999999))
print(int(2.999))
print("Integer to Anthor datatype conversions")
num = 10
print(type(num), num)
float_val = float(num)
str_val = str(num)
bool_val = bool(num)
print(float_val, type(float_val))
print(str_val,type(str_val))
print(bool_val, type(bool_val))

#print(list(num)) - typeerror

print("Float to int, strin, boolean typeconversions")
val = 4.56
print(val,type(val))
int_val = int(val)
print(int_val, type(int_val))
str_val = str(val)
print(str_val, type(str_val))
bool_val = bool(val)
print(bool_val, type(bool_val))

print("string type interger value to int, float, bool, list, tuple, and set type")

s="4563"
print(s, type(s))
print(int(s),float(s),list(s),tuple(s),bool(s),set(s))
u="45633"
print(int(u),float(u),list(u),tuple(u),bool(u),set(s))
V="suhaas"
print(list(V),tuple(V),bool(V),set(V))

n1 = 10
n2 = 3
print(n1>>n2)
print(n1<<n2)
