import os

class FileHandler:
    @staticmethod
    def save_uploaded_file(file_content: bytes, destination: str):
        with open(destination, "wb") as f:
            f.write(file_content)

    @staticmethod
    def list_files(directory: str):
        return os.listdir(directory)

file_handler = FileHandler()
