import os
#select the direcoty whose content want to list
directory_path='/'

#use the os module to list the directory content
contents=os.listdir(directory_path)

#print the content of directory
print(contents)