import os
import os.path
import stat
import time


def explore(path):
    '''recursively generates every single path that's in a directory and other dirs inside of it'''
    try:
        dirlist = os.scandir(path)
        for elem in dirlist:
            elem_path = os.path.join(path, elem.name)
            stats = elem.stat()
            if stat.S_ISDIR(stats.st_mode):
                yield elem_path
                yield from explore(elem_path)
            else:
                yield elem_path
    except PermissionError:
        pass


def log(initial_path, message):
    '''are docstrings supposed to be useless just so I don't get accused of LLM?'''

    log_file = os.path.join(initial_path, 'log.txt')

    try:
        with open(log_file, 'r') as f:
            prev = f.read()
    except FileNotFoundError:
        prev = ''

    with open(log_file, 'w') as f:
        f.write(prev + time.strftime("[%Y-%m-%d %H:%M:%S] ", time.gmtime()) + message + '\n')


def get_abs_path(abs_path, cur_path):
    '''make a relative path into an absolute path if it isn't already'''
    if not os.path.isabs(cur_path):
        return os.path.abspath(os.path.join(abs_path, cur_path))
    else:
        return os.path.abspath(cur_path)
