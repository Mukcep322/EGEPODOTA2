a=[]
for w in range(11111, 66666):
    if str(w)[0] not in '123' and str(w).count('5') >=1 and w%2==0:
        a.append(w - 11110)
print(min(a))
print(sorted(['А','К','Ц','Е','Н','Т']))