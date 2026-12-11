
list2=[]
'''
with open ("students.csv", 'r') as file:
    line=file.readline()
    print(line)
    while line:
        read=line.strip('\n')
        print(line)
       # list2.append(read)
        line=file.readline()
'''

list1=[]
with open("students.csv", 'r') as file:
    #line=file.readline().strip('\n')
    #while len(file)!=0:
    #line=1
    line=file.readline().strip('\n')
    print(line.split(','))
    while line:
        line2=file.readline().strip('\n').split(',')
        #line2=line.split(',')
        #list1.append(line)
        print(line2)
        line=file.readline().strip('\n').split(',')


    
print(list1)
'''
list2=[]
with open("students.csv", "r") as file:
    #print(file.readline().strip('\n').split(','))
    line = (file.readline().strip('\n,$'))
    line.split(',')
   # line = file.readline() 
    #list2.append(line)       #referred google
    while line:
      line2=line.strip('\n').split(',')
      list2.append(line2)
      line=file.readline() 
print(list2)
'''