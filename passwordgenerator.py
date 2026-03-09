import random
c_latters=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
s_latters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','@','#','$','%','^','&','*','(',')','_','-']
password=""

print('------------------welcome to Password Generator----------------');

n_clatters=int(input("Enter how many capital latters you want: ")) # it take numbers of capital latter user want
n_slatters=int(input("Enter how many small laters you want: ")) # it take numbers of small latter user want
n_numbers=int(input("Enter how many numbers you want: ")) # it take numbers of numbers user want
n_symbols=int(input("Enter how many symbols you want: ")) # it take numbers of symbols user want

if(n_clatters+n_slatters+n_numbers+n_symbols>=8 and n_clatters+n_slatters+n_numbers+n_symbols<=16):
    #it provide the range of the password minimum length is 8 and maximum length is 16
    for i in range(0,n_clatters): 
        char=random.choice(c_latters) # it choose random latters from c_latters
        password+=char
    for i in range(0,n_slatters):
        char=random.choice(s_latters) # it choose random small latters from s_latters
        password+=char
    for i in range(0,n_numbers):
        char=random.choice(numbers) # it choose random numbers from numbers
        password+=char
    for i in range(0,n_symbols):
        char=random.choice(symbols) # it choose random symbols from symbols
        password+=char
    print("Your Generated Password is ", password)
else:
    print('Password range must be within the range(8 to 16)')
