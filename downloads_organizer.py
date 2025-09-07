from os import listdir
from os.path import isfile, join
import os
import shutil

file_path = "C:/Users/kofil/OneDrive/Desktop/downloads_test"

files = [ f for f in listdir(file_path) if isfile(join(file_path, f))]

file_list = []
filetype_dict ={}

for file in files:
    filetype = os.path.splitext(file)[1][1:]  # Gets extension without the dot
    "filetype= file.split("'.'")[1]"
if filetype not in file_list:
    file_list.append(filetype)

new_folderName = file_path+"/"+filetype+"_folder"
filetype_dict[filetype] = str(new_folderName)

"""if os.path.isdir(new_folderName) == True:'
    continue   
else:
    os.mkdir(new_folderName)"""
if not os.path.isdir(new_folderName):
    os.mkdir(new_folderName)

    i = 1
    for file in files:
        src_path= file_path + "/" +file
        "filetype = file.split("'.'")[1]"
        filetype = os.path.splitext(file)[1][1:]  # Gets extension without the dot

        if filetype in filetype_dict:
            dstpath = filetype_dict[str(filetype)]
            shutil.move(src_path, dstpath)
            print(i, '.', file,src_path, "- moved to -", dstpath)
            i += 1