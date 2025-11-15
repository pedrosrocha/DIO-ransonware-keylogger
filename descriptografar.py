from cryptography.fernet import Fernet
import os

key = 'pMyL2ShtC4T74KsR2WLKYxWHLeQO3t7zBtGLz3tQ8k8='


def decrypt_file(file, key):
    fer = Fernet(key)
    with open(file, "rb") as f:
        data = f.read()
        decrypted_data = fer.decrypt(data)
    with open(file, "wb") as f:
        f.write(decrypted_data)


def find_files(dir):
    path_list = []
    for root, _, files in os.walk(dir):
        for name in files:
            path = os.path.join(root, name)
            if name != "ransonware.py" and not name.endswith(".key"):
                path_list.append(path)
        return path_list


def main():
    files = find_files("test_files")
    for file in files:
        decrypt_file(file, key)

    print("arquivos restaurados")


if __name__ == "__main__":
    main()
