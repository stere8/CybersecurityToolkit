from pathlib import Path
from datetime import datetime, timezone
from hashing.hasher import hash_file

def timestamp_convert(timestamp):
    return datetime.fromtimestamp(timestamp,tz=timezone.utc)


def inspect_file(file_input):
    file = Path(file_input)

    file_data = {}

    if not file.exists():
        raise FileNotFoundError("The selected path does not exists")
    elif file.is_dir():
        raise IsADirectoryError("The selected path is a directory")
    elif file.is_file():

        file_stat = file.stat()
        file_data = {
        'File Name' : file.name,
        'File Stem' : file.stem,
        'File Extension' : file.suffix,
        'Parent Directory' : file.parent,
        'Resolved Path'    : file.resolve(),
        'Absolute Path'    : file.absolute(),
        'File size' : file_stat.st_size,
        'Creation time' : timestamp_convert(file_stat.st_ctime),
        'Modification time'    : timestamp_convert(file_stat.st_mtime),
        'Access time' : timestamp_convert(file_stat.st_atime),
        'Raw Creation time' : file_stat.st_ctime,
        'Raw Modification time'    : file_stat.st_mtime,
        'Raw Access time' : file_stat.st_atime,
        'SHA-256' : hash_file(file)
    }

    return file_data


if __name__ == "__main__":

    file_input =  input("Please input the full path for the path to analyze: ")
    try:
        file_data = inspect_file(file_input)
        for key, value in file_data.items():
                print(f"{key}: {value}")
    except (FileNotFoundError ,IsADirectoryError)as e:
        print(f'There was an error inspecting the files {e}')

