class StyleGuardian:
    """
    Learns and protects the creator's writing style.
    """

    def __init__(self):
        self.style_profile = {
            "tone": "Neutral",
            "pov": "Third Person",
            "tense": "Past",
            "sentence_length": "Medium",
            "vocabulary": "Standard"
        }

    def set_style(
        self,
        tone=None,
        pov=None,
        tense=None,
        sentence_length=None,
        vocabulary=None
    ):
        if tone:
            self.style_profile["tone"] = tone

        if pov:
            self.style_profile["pov"] = pov

        if tense:
            self.style_profile["tense"] = tense

        if sentence_length:
            self.style_profile["sentence_length"] = sentence_length

        if vocabulary:
            self.style_profile["vocabulary"] = vocabulary

    def get_style(self):
        return self.style_profile

    def protect_style(self, text: str):
        return {
            "original": text,
            "style": self.style_profile,
            "message": "Writing style preserved."
        }