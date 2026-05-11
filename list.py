my_list = [1,2,3,4,5,6,7,8,9,10]
print(my_list)


name= ["tanveer", 1,2,3,]
print(name)


my_grosary_list = ["wheat", "rice"]
print(my_grosary_list)
print(my_grosary_list[0])
print(my_grosary_list[-1])


fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])
fruits [1]= "Mango"
del fruits[2]
print(fruits)



# list comprehension



a=[s for s  in range (150)]
print(a)


#for even

a=[s for s in range (150) if s%2==0]
print(a)

#for power use **

d=[3**i for i in range(10)]
print(d)



# append
q=[1,2,3]
q.append (4)
print(q)



#for insert new value between two values



a=[1,2,3,4,5,6,7,8,9,10]
a.insert(6,"banana")
print(a)



# foe sort the element in order form


int = [567,97,10,0,2334]

int.sort()
print(int)


fruits = ["lichi", "banana", "cherry"]
fruits.sort()
print(fruits)


#for removing element
a=[1,2,3]
a.pop(2)
print(a)


# for clear

a=[1,2,3,4,5,6,7,8,9,10]
a.clear()
print(a)


# for reverse
a=['banana','kiwi','lichi']
a.reverse()
print(a)

print(a.index("banana"))
print(a.count("banana"))



# function call


a=[1,2,3,4,5,6,7,8,9,10]
print(len(a))
print(max(a))
print(min(a))
print(sum(a))


# for seq - list

name = 'tanveer'
print(list(name))


#for loop in list
for element in name:
    print(element *2, end=" ")