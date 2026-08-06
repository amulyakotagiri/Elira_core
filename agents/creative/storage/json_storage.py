import json
import os

from storage.storage import Storage


class JSONStorage(Storage):
    """
    JSON file storage backend.
    """

    def save(self, path: str, data):

        directory = os.path.dirname(path)

        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    def load(self, path: str):

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def exists(self, path: str):

        return os.path.exists(path)

    def delete(self, path: str):

        if self.exists(path):

            os.remove(path)