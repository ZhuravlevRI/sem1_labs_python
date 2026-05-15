import os
import os.path
import shutil
import stat
import time

import tabulate

import functions


def ls(path='.', detailed=False):
    '''output list of directories and files in path. optional detailed list with different properties of each item'''
    if not os.path.exists(path):
        raise FileNotFoundError()

    dirlist = os.scandir(path)
    if not detailed:
        output = ''
        for elem in dirlist:
            name = elem.name
            if ' ' in name:
                output += "'" + name + "' "
            else:
                output += name + ' '
        return output.strip()
    else:
        output = []
        for elem in sorted(dirlist, key=lambda x: x.name):
            name = elem.name
            stats = elem.stat()
            mode = stats.st_mode
            size = stats.st_size
            mod_time = time.gmtime(stats.st_mtime)
            output.append([stat.filemode(mode), size, time.strftime("%d/%m/%Y %H:%M:%S", mod_time), name])
        return tabulate.tabulate(output)


def cd(path='.'):
    '''change working directory to path'''
    os.chdir(path)


def cat(path):
    '''output contents of path'''
    if os.path.isdir(path):
        raise IsADirectoryError()
    with open(path, 'r') as file:
        return file.read()


def cp(path_src, path_dst, r=False):
    '''copy everything from path_src to path_dst'''

    if not os.path.exists(path_src):
        raise FileNotFoundError()

    if not r:
        if os.path.isdir(path_src):
            raise IsADirectoryError()
        shutil.copy2(path_src, path_dst)
    else:
        if os.path.isdir(path_src):
            if os.path.exists(path_dst):
                dest_path = os.path.join(path_dst, os.path.basename(path_src))
            else:
                dest_path = path_dst
            shutil.copytree(path_src, dest_path, dirs_exist_ok=True)
        else:
            shutil.copy2(path_src, path_dst)


def mv(path_src, path_dst):
    '''move everything from path_src to path_dst'''
    shutil.move(path_src, path_dst)


def rm(path, r=False):
    '''remove a file or directory located in path'''
    if not os.path.exists(path):
        raise FileNotFoundError()

    if r:
        shutil.rmtree(path)
    else:
        if os.path.isdir(path):
            raise IsADirectoryError()
        os.remove(path)
