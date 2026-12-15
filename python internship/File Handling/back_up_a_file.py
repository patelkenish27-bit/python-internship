file1=str(input("enter the file name to copy :"))
with open(file1,'r') as file1 :
    data=file1.read()
    file1.close()
file2=str(input("enter the file name to save backup :"))
with open(file2,'w') as file2 :
    file2=file2.write(data)
  