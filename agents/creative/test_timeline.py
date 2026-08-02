from timeline.timeline_manager import TimelineManager


timeline = TimelineManager()

timeline.add_event(
    chapter=1,
    title="John meets Alice",
    location="Lumina",
    characters=["John", "Alice"]
)

timeline.add_event(
    chapter=5,
    title="Dragon attacks",
    location="Dark Forest",
    characters=["John"]
)

timeline.add_event(
    chapter=3,
    title="War begins",
    location="Silver Kingdom"
)

print("\nAll Events\n")

for event in timeline.get_events():
    print(event)

print("\nChapter 3 Events\n")

for event in timeline.get_chapter_events(3):
    print(event)