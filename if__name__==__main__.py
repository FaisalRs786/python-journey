# we use this statement before function calling statemt because if we dont use this statement then if we import that file the function is calls and runs automatically in imported file
# what is mean of this statement mrans if name == main, here name is name of file from which the function calls ( if the name of file is main then the function runs other wise not runs )
# here we import importing_example_file and  use key word if __name == "main" and function does not runs when import and then call function in main file to run
import importing_example_file # here we import file
importing_example_file.well() #function call agian in this main file 


