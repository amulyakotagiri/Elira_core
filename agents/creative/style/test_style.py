from style.style_guardian import StyleGuardian

guardian = StyleGuardian()

guardian.set_style(
    tone="Dark Fantasy",
    pov="First Person",
    tense="Past",
    sentence_length="Long",
    vocabulary="Advanced"
)

print(guardian.get_style())

print()

result = guardian.protect_style(
    "I stepped into the forgotten temple."
)

print(result)