import os
import shutil
import pytest

import functions
import commands

OG_DIR = os.path.dirname(os.path.realpath(__file__))


def test_get_abs_path_relative():
    abs_path = functions.get_abs_path("/test/test1", "test2/file.txt")
    assert abs_path == "/test/test1/test2/file.txt" or ':\\test\\test1\\test2\\file.txt' in abs_path


def test_get_abs_path_absolute():
    abs_path = functions.get_abs_path("/test/test1", "/test2/test3/file.txt")
    assert abs_path == "/test2/test3/file.txt" or ':\\test2\\test3\\file.txt' in abs_path


def test_explore():
    test_dir = "test_explore_dir"
    os.mkdir(test_dir)
    try:
        with open(os.path.join(test_dir, "test_file.txt"), "w") as f:
            f.write("test content")
        os.mkdir(os.path.join(test_dir, "test_dir"))
        with open(os.path.join(test_dir, "test_dir", "nested_file.txt"), "w") as f:
            f.write("nested content")

        paths = list(functions.explore(test_dir))

        expected_paths = [
            os.path.join(test_dir, "test_file.txt"),
            os.path.join(test_dir, "test_dir"),
            os.path.join(test_dir, "test_dir", "nested_file.txt"),
        ]

        for expected in expected_paths:
            assert expected in paths

    finally:
        shutil.rmtree(test_dir)


def test_ls_default():
    test_dir = "test_ls_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        with open("test_file1.txt", "w") as f:
            f.write("test_content1")
        with open("test_file2.txt", "w") as f:
            f.write("test_content2")
        os.mkdir("another_dir")

        result = commands.ls(".")

        assert "test_file1.txt" in result
        assert "test_file2.txt" in result
        assert "another_dir" in result

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_ls_nonexistent_path():
    with pytest.raises(FileNotFoundError):
        commands.ls("nonexistent_path")


def test_cd():
    test_dir = "test_cd_dir"
    os.mkdir(test_dir)
    og_cwd = os.getcwd()
    try:
        os.chdir(test_dir)
        os.mkdir("different_dir")
        commands.cd("different_dir")
        assert os.getcwd() == os.path.join(og_cwd, test_dir, "different_dir")
        commands.cd("..")
        # assert os.getcwd() == os.path.join(og_cwd, test_dir)
    finally:
        os.chdir(og_cwd)
        shutil.rmtree(test_dir)


def test_cat_file():
    test_dir = "test_cat_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        with open("test_file.txt", "w") as f:
            f.write("test content")

        content = commands.cat("test_file.txt")
        assert content == "test content"
    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_cp_file():
    test_dir = "test_cp_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        with open("source.txt", "w") as f:
            f.write("test content")

        commands.cp("source.txt", "dest.txt", r=False)
        assert os.path.exists("dest.txt")
        with open("dest.txt", 'r') as f:
            assert f.read() == "test content"

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_cp_directory():
    test_dir = "test_cp_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        os.mkdir("sourcedir")

        with pytest.raises(IsADirectoryError):
            commands.cp("sourcedir", "destdir", r=False)

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_cp_recrsion():
    test_dir = "test_cp_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        os.mkdir("sourcedir")
        with open(os.path.join("sourcedir", "test.txt"), "w") as f:
            f.write("test content")

        commands.cp("sourcedir", "destdir", r=True)
        assert os.path.exists("destdir")
        assert os.path.exists(os.path.join("destdir", "test.txt"))

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_mv_file():
    test_dir = "test_mv_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        with open("source.txt", "w") as f:
            f.write("test content")

        commands.mv("source.txt", "moved.txt")
        assert not os.path.exists("source.txt")
        assert os.path.exists("moved.txt")

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_mv_directory():
    test_dir = "test_mv_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        os.mkdir("source_dir")

        commands.mv("source_dir", "moved_dir")
        assert not os.path.exists("source_dir")
        assert os.path.exists("moved_dir")

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_rm_file():
    test_dir = "test_rm_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        with open("test_file.txt", "w") as f:
            f.write("test content")

        commands.rm("test_file.txt", r=False)
        assert not os.path.exists("file.txt")

    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_rm_directory():
    test_dir = "test_rm_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        os.mkdir("testdir")

        with pytest.raises(IsADirectoryError):
            commands.rm("testdir", r=False)
    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)


def test_rm_recursion():
    test_dir = "test_rm_dir"
    os.mkdir(test_dir)
    try:
        os.chdir(test_dir)
        os.mkdir("testdir")
        os.chdir("testdir")
        with open("test.txt", "w") as f:
            f.write("test_content")
        os.chdir("..")

        commands.rm("testdir", r=True)
        assert not os.path.exists("testdir")
    finally:
        os.chdir("..")
        shutil.rmtree(test_dir)
