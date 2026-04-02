from pathlib import Path
from mimetypes import guess_type
from typing import Iterator
import mutagen


def get_audio_files(directory: str | Path, recursive: bool = False) -> Iterator[Path]:
    path = Path(directory)

    if not path.is_dir():
        raise ValueError(
            f"Path to the directory '{directory}' could not be found. Please, make sure the path is valid.")

    #choose whether we should iterate through files recursively or not
    items = path.rglob("*") if recursive else path.iterdir()
    for item in items:
        if item.is_file():
            # returns a tuple with 2 elements: file type and encoding
            ftype, _ = guess_type(item)
            if ftype and ftype.startswith("audio/"):
                yield item


result = get_audio_files("/home/defu/repos/deka/data", recursive=True)
for i in result:
    print(i)