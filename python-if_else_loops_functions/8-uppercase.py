#!/usr/bin/python3
def uppercase(str):
    new_str = ""
    for i in range (len(str)):
        if ord(str[i]) >= 97 and ord(str[i]) <= 122:
            new_str += chr(ord(i) - 32)
        else:
            new_str += i
    return new_str
