import os
import shutil

template = {
    'config': ('keys.cfg', 'main-user.cfg', 'places-def.cfg', 'places-user.cfg', 'save-user.cfg', 'spacecraft.cfg')
}

curr = 'C:\\Users\\kondr\\Desktop\\0980e_Patch'
dest = 'C:\\Users\\kondr\\Desktop\\0980e_Patch\\locations\\test'

os.makedirs(dest)

def copy_files_to_directory(path):
    for key in template:
        if not os.path.exists(dest + '\\' + key):
            os.makedirs(dest + '\\' + key)
        for value in template[key]:
            shutil.copy(path + '\\' + key + '\\' + value, dest + '\\' + key + '\\' + value)

copy_files_to_directory(curr)
