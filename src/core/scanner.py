from pathlib import Path
from mimetypes import guess_type
import mutagen


def get_audio_files(dir):
    path = Path(dir)

    if not path.is_dir():
        raise ValueError(f"Path to the directory '{dir}' could not be found. Please, make sure the path is valid.")
    for child in path.iterdir():
        # returns a tuple with 2 elements: file type and encoding
        ftype = guess_type(child)[0]
        if child.is_file() and ftype and ftype.startswith("audio/"):
            yield child


files = get_audio_files("/home/defu/repos/deka/data")

for file in files:
    print(file)
