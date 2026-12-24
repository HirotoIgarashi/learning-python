from src.module import directory


def setup_function():
    # print("前処理（関数単位）")
    directory.change_current_directory("/home/hiroto/Projects/learning-python/WorkDir/")


def teardown_function():
    print("後処理（関数単位）")
    directory.remove_directory("/home/hiroto/Projects/learning-python/WorkDir/TestDir")


def test_get_current_directory():
    dir = directory.get_current_directory()
    print(dir + "\n")
    assert dir == "/home/hiroto/Projects/learning-python/WorkDir"


def test_create_directory():
    directory.create_directory("TestDir")
    assert directory.is_dir_exists("TestDir")


def test_change_directory():
    directory.create_directory("TestDir")
    directory.change_current_directory("TestDir")
    assert (
        directory.get_current_directory()
        == "/home/hiroto/Projects/learning-python/WorkDir/TestDir"
    )


def test_remove_directory():
    directory.create_directory("TestDir")
    directory.remove_directory("TestDir")
    assert not directory.is_dir_exists("TestDir")
