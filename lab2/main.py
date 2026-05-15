import os
import os.path
import shlex

import commands
import functions


def run():
    initial_path = os.path.abspath('.')
    os.chdir(os.path.expanduser('~'))
    path = os.path.abspath('.')
    error_message = ''
    output = ''

    while True:
        try:
            if error_message:
                print(error_message)
                functions.log(initial_path, error_message)
                error_message = ''
            if output:
                print(output)
                output = ''

            inp = shlex.split(input(f'{path}> '))
            functions.log(initial_path, f'{path}> ' + ' '.join(inp))

            if len(inp) == 0:
                continue

            if inp[0] == 'ls':
                detailed = (len(inp) > 1 and inp[1] == '-l')
                if not detailed:
                    if len(inp) == 1:
                        rel_path = '.'
                    else:
                        rel_path = inp[1]
                else:
                    if len(inp) == 2:
                        rel_path = '.'
                    else:
                        rel_path = inp[2]

                ls_path = functions.get_abs_path(path, rel_path)
                try:
                    output = commands.ls(ls_path, detailed)
                except FileNotFoundError:
                    error_message = 'ERROR: No such file or directory'
                except PermissionError:
                    error_message = 'ERROR: Permission denied'

            elif inp[0] == 'cd':
                try:
                    if len(inp) == 1:
                        cd_path = os.path.expanduser('~')
                    elif inp[1] == '~':
                        cd_path = os.path.expanduser('~')
                    else:
                        cd_path = functions.get_abs_path(path, inp[1])

                    commands.cd(cd_path)
                    path = cd_path
                except IndexError:
                    pass
                except FileNotFoundError:
                    error_message = 'ERROR: No such file or directory'
                except PermissionError:
                    error_message = 'ERROR: Permission denied'

            elif inp[0] == 'cat':
                try:
                    if len(inp) < 2:
                        error_message = 'ERROR: cat: missing operand'
                    else:
                        cat_path = functions.get_abs_path(path, inp[1])
                        output = commands.cat(cat_path)
                except IndexError:
                    error_message = 'ERROR: cat: missing operand'
                except IsADirectoryError:
                    error_message = 'ERROR: cat: operand should not be a directory'
                except FileNotFoundError:
                    error_message = 'ERROR: No such file or directory'
                except PermissionError:
                    error_message = 'ERROR: Permission denied'

            elif inp[0] == 'cp':
                try:
                    if len(inp) < 3:
                        error_message = 'ERROR: cp: missing operand'
                    else:
                        recursion = inp[1] == '-r'
                        src_idx = 2 if recursion else 1
                        dst_idx = 3 if recursion else 2

                        if len(inp) <= dst_idx:
                            error_message = 'ERROR: cp: missing operand'
                        else:
                            cp_src = functions.get_abs_path(path, inp[src_idx])
                            cp_dst = functions.get_abs_path(path, inp[dst_idx])
                            commands.cp(cp_src, cp_dst, recursion)
                except IsADirectoryError:
                    error_message = 'ERROR: cp: use -r'
                except FileNotFoundError as e:
                    error_message = f'ERROR: {str(e)}'
                except PermissionError:
                    error_message = 'ERROR: Permission denied'

            elif inp[0] == 'mv':
                try:
                    if len(inp) < 3:
                        error_message = 'ERROR: mv: missing operand'
                    else:
                        mv_src = functions.get_abs_path(path, inp[1])
                        mv_dst = functions.get_abs_path(path, inp[2])
                        commands.mv(mv_src, mv_dst)
                except IndexError:
                    error_message = 'ERROR: mv: missing operand'
                except FileNotFoundError:
                    error_message = 'ERROR: No such file or directory'
                except PermissionError:
                    error_message = 'ERROR: Permission denied'

            elif inp[0] == 'rm':
                try:
                    if len(inp) < 2:
                        error_message = 'ERROR: rm: missing operand'
                    else:
                        recursion = inp[1] == '-r'
                        rm_path_str = inp[2] if recursion else inp[1]

                        if rm_path_str == '..' or rm_path_str == '/' or rm_path_str == '.':
                            error_message = f'ERROR: Cannot delete {rm_path_str}'
                        else:
                            rm_path = functions.get_abs_path(path, rm_path_str)
                            confirmation = input(f'Delete {rm_path}?\n[Y/n] ').strip().lower() in ['y', '']
                            if confirmation:
                                commands.rm(rm_path, recursion)
                            else:
                                error_message = 'Operation cancelled'
                except IsADirectoryError:
                    error_message = 'ERROR: rm: Cannot remove directory, use -r'
                except FileNotFoundError:
                    error_message = 'ERROR: No such file or directory'
                except PermissionError:
                    error_message = 'ERROR: Permission denied'

            elif inp[0] == 'exit':
                return
            else:
                error_message = f'ERROR: No such command: {inp[0]}'

        except KeyboardInterrupt:
            print("^C")
            return
        except Exception as e:
            error_message = f'ERROR: Unexpected exception: {str(e)}'
            continue


if __name__ == '__main__':
    run()
