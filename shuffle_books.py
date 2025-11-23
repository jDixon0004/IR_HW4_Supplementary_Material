import random

f = open("./books.txt", 'r')

books_list = f.readlines()

f.close()

random.shuffle(books_list)

f_shuffle = open("./shuffled_books.txt", 'w')

for book in books_list:
    f_shuffle.write(book)

f_shuffle.close()
