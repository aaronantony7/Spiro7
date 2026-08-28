from tkinter import filedialog as fd
import os

class files:
    def __init__(self):
        self.folder = None
        self.filename = None
        self.filepath = None

    def select_music_dir(self):
        self.folder = fd.askdirectory(title = "SELECT THE MUSIC FOLDER")

    def get_filepaths(self):
        paths = []
        if not self.folder or not os.path.isdir(self.folder):
            return paths
        exts = ('.mp3', '.wav' , '.m4a')
        for dirpath , _dirs , filenames in os.walk(self.folder):
            for fname in filenames:
                if fname.lower().endswith(exts):
                    self.filepath = os.path.join(dirpath,fname)
                    paths.append(self.filepath)            
        return paths 

    def get_filenames(self):
        names = []
        if not self.folder or not os.path.isdir(self.folder):
            return names
        exts = ('.mp3', '.wav', '.flac', '.m4a')
        for dirpath , _dirs , filenames in os.walk(self.folder):
            for fname in filenames:
                if fname.lower().endswith(exts):
                    self.filename = fname
                    names.append(self.filename)           
        return names
    
    def get_music_dir(self):
        if self.folder:
            return self.folder