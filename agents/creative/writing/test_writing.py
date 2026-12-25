from writing.writing_assistant import WritingAssistant

assistant = WritingAssistant()

print(assistant.continue_scene(
    "John opened the ancient door..."
))

print()

print(assistant.rewrite(
    "The castle was very big."
))

print()

print(assistant.improve_dialogue(
    "Hello."
))

print()

print(assistant.describe_location(
    "Lumina"
))