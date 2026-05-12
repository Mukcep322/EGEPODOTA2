from itertools import product

alphabet = "PROLIV"  # Алфавит
length = 6        # Длина слова
count = 0

for word_tuple in product(alphabet, repeat=length):
    word = ''.join(word_tuple)
    
    if('P' in word):
        count+=1

print(count)