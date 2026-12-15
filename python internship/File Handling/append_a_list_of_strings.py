
filename=str(input("enter the file name :"))
data=str(input("enter the data"))
with open(filename,"a") as file :
   
 file.writelines(data)


 file.close()

print("Data appended successfully!")