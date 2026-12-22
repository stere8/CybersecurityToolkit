import hashlib

def hash_file(file_path):
    with open(file_path,"rb") as handle:
        read_bytes = handle.read()
        hash_data = hashlib.sha256(read_bytes)
        return hash_data.hexdigest()


if __name__ == "__main__":

    file = input("Paste the path to the file to hash: ")
    print(hash_file(file))