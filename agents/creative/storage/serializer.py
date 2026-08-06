from dataclasses import asdict, is_dataclass
from datetime import datetime


class Serializer:
    """
    Converts ELIRA objects into dictionaries and back.
    """

    @staticmethod
    def serialize(obj):

        if is_dataclass(obj):
            data = asdict(obj)
        else:
            data = obj

        return Serializer._serialize(data)

    @staticmethod
    def _serialize(value):

        if isinstance(value, datetime):
            return value.isoformat()

        if isinstance(value, dict):
            return {
                key: Serializer._serialize(val)
                for key, val in value.items()
            }

        if isinstance(value, list):
            return [
                Serializer._serialize(item)
                for item in value
            ]

        return value

    @staticmethod
    def deserialize(data, cls):

        data = Serializer._deserialize(data)

        return cls(**data)

    @staticmethod
    def _deserialize(value):

        if isinstance(value, dict):

            result = {}

            for key, val in value.items():

                if (
                    isinstance(val, str)
                    and (
                        key.endswith("_at")
                        or key in (
                            "started_at",
                            "last_activity"
                        )
                    )
                ):

                    try:
                        result[key] = datetime.fromisoformat(val)
                        continue
                    except ValueError:
                        pass

                result[key] = Serializer._deserialize(val)

            return result

        if isinstance(value, list):

            return [
                Serializer._deserialize(item)
                for item in value
            ]

        return value