class MemoryRetriever:
    """
    Retrieves memories matching a query.
    """

    def retrieve(

        self,

        short_memory,

        long_memory,

        query

    ):

        results = []

        results.extend(

            short_memory.search(query)

        )

        results.extend(

            long_memory.search(query)

        )

        return results