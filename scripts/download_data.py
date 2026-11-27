from pathlib import Path
from urllib.request import urlretrieve

import shutil


URL       = "https://zenodo.org/record/7828405/files/full_dataset.zip?download=1"
DATA      = Path("data")
DIRECTORY = DATA / "underwater_caves"
ARCHIVE   = DIRECTORY / "full_dataset.zip"


def download_data() -> None:

    DIRECTORY.mkdir(parents = True,
                    exist_ok = True)

    if not ARCHIVE.exists():

        print("Downloading underwater caves dataset...")

        urlretrieve(URL,
                    ARCHIVE)

    else:
        print("Archive already downloaded.")

    print("Extracting dataset...")

    shutil.unpack_archive(ARCHIVE,
                          DIRECTORY)

    ARCHIVE.unlink()

    print(f"Dataset ready: {DIRECTORY}")


if __name__ == "__main__":
    download_data()