class OpenRouterFilters:
    """
    Filters OpenRouter models.
    """

    @staticmethod
    def free_models(models):

        free = []

        for model in models:

            model_id = str(
                model.get("id", "")
            ).lower()

            # OpenRouter free models usually have
            # :free in their model ID.
            if ":free" in model_id:

                free.append(model)

            # Also support the special openrouter/free
            # router model.
            elif model_id == "openrouter/free":

                free.append(model)

        return free