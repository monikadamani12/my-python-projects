""" set is collection of unorederd(no index) item 
each element in set must be unique and immutable. 
we can store int ,boolean,float ,string and tuple in sets but cant store dict and list b\c mutable nature
set are also start with {} like dict
set ignore duplicate value """
collection={1,2,3,3,3,4,5,"hello","world","hello"}      #duplicate val will be ignored
print(collection)
print(type(collection))
print(len(collection))          #len also ignore duplicate item in set