class OpenRouterFilters:
    """
    Filters OpenRouter models.
    """

    @staticmethod
    def free_models(models):

        free = []

        for model in models:

            model_id = model["id"].lower()

            if ":free" in model_id or model_id.endswith("/free"):

                free.append(model)

        return free