import hashlib


def hash_file(file_path):
    digest = hashlib.sha256()
    with open(file_path, "rb") as stream:
        while True:
            reacived = stream.read(64 * 1024)
            if reacived == b"":
                break
            digest.update(reacived)

        return digest.hexdigest()


if __name__ == "__main__":

    file = input("Paste the path to the file to hash: ")
    print(hash_file(file))
