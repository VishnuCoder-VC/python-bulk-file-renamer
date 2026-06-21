import os

class BulkFileRenamer:
    def __init__(self, path):
        self.path = path
        
    def rename_files(self):    

        if not os.path.isdir(self.path):
            print("The specified folder does not exist.")
            return
        
        files = os.listdir(self.path)
        
        replace_name = input("Enter the name to replace in the files: ")
        
        index = 0
        for file in files:
            end = os.path.splitext(file)[-1]
            
            
            if os.path.isdir(os.path.join(self.path, file)):
                continue
            
            if os.path.splitext(file)[0] == replace_name:
                continue
            
            index += 1
            
            old_path = os.path.join(self.path, file)
            new_name = os.path.join(self.path, f"{replace_name}_{index}{end}")
            
            os.rename(old_path , new_name)
            
            
        
        
if __name__ == "__main__":
    path = input("Enter the path of the folder to rename files: ")
    
    renamer = BulkFileRenamer(path)

    renamer.rename_files()