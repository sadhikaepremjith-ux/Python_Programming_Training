nums=[1,2,3,4,5,6,7,8]

even_nos=list(filter(lambda x:x%2==0,nums ))
odd_nos=list(filter(lambda x:x%2!=0,nums ))
print(even_nos)
print(odd_nos)