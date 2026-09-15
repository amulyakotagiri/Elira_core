from sentence_transformers import SentenceTransformer


class MemoryEmbedder:
    """
    Converts ELIRA memories and queries into semantic vectors.
    """

    def __init__(
        self,
        model_name="all-MiniLM-L6-v2"
    ):
        self.model = SentenceTransformer(
            model_name
        )

    def encode(
        self,
        text: str
    ):

        return self.model.encode(
            text,
            normalize_embeddings=True
        )

    def encode_many(
        self,
        texts: list[str]
    ):

        return self.model.encode(
            texts,
            normalize_embeddings=True
        )

    @property
    def dimension(self):

        return self.model.get_embedding_dimension()