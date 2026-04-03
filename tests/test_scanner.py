import pytest
import shutil
from pathlib import Path
from src.core.scanner import get_audio_files


@pytest.fixture(scope="class")
def setup_class_data(tmp_path_factory):
    # create two test directories (parent and child)
    test_dir = tmp_path_factory.mktemp("test_dir")
    sub_dir = test_dir / "sub_dir"
    sub_dir.mkdir(parents=True)

    files_source = Path(__file__).parent / "data"
    if files_source.exists():
        shutil.copytree(files_source, test_dir, dirs_exist_ok=True)
        shutil.copytree(files_source, sub_dir, dirs_exist_ok=True)
    return test_dir


class TestGetAudioFilesPositive:

    def test_recursive_scan(self, setup_class_data):
       found_files = list(get_audio_files(setup_class_data, recursive=True))
       assert len(found_files) == 2
       print(found_files)
       for p in found_files:
           assert p.exists()
           print(f"{p} ---> Exists! ")

