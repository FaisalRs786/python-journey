import os
class clearcutter:
    def __init__(self):
        pass

    def take_file_path_and_type(self, file_path , file_type):
        self.file_path = file_path
        self.file_type = file_type

    def rename_file_name(self):
        i = 10
        files  = os.listdir(self.file_path)
        print(self.file_path)
        print(self.file_type)
        for file in files:
            if file.endswith(self.file_type):
                os.rename(f"{self.file_path}/{file}" , f"{self.file_path}/{i}.{self.file_type}")
                i = i+1
                

file_paths = str(input("enter files path folder name"))
file_types = str(input("enter files type "))
obj1 = clearcutter()
obj1.take_file_path_and_type(file_paths , file_types)
obj1.rename_file_name()
