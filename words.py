import itertools
import string

letters = string.ascii_lowercase  # 26 characters (a-z)

count = 0

for word in itertools.product(letters, repeat=5):
    print(''.join(word))   # convert tuple to string
    count += 1
    
    if count == 100:   # print only 100 words
        break