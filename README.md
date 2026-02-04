# Hey, welcome!
My name is Sarah and these are my Python files to solve all AoC puzzles. The `/year/` folder are the submissions, the `/utils/` folder are where all my helper function reside.  

# Boileplate AoC template:
Create a boilerplate code for each year and day by calling `py utils/create_new_files.py` in `/year/` folder and follow the written 

# Utils folder
There are 3 files inside the folder:
1. create_new_files.py  
This is a script that automatically creates input.txt and day.py file in their respective year folder and day.
2. main_template.py  
This is the boilerplate for all of my AoC python project.
3. utils.py  
This is a helper function that automatically gets the puzzle string from `/input/input_{day}.txt`

# /{year}/input folders
I am putting the files in this folder as .gitignore. However, this is how my directory be looking like.

![Directory format](directory.png)

The way I do it is: for every `day_{day}.py`, there is an `input_{day}.txt` where the is just copy-pasted from the AoC