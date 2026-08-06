from session.session_manager import SessionManager


manager = SessionManager()

session = manager.create_session(

    project="ELIRA Novel",

    chapter=5,

    user="Vyankatesh"

)

session.active_model = "Qwen3-8B"

session.active_provider = "OpenRouter"

session.active_capability = "creative_writing"

session.add_history(

    "Continue Chapter 5."

)

session.add_history(

    "Rewrite dialogue."

)

session.add_note(

    "Writing style should stay dark fantasy."

)

print("Active Session\n")

print(manager.get_active_session())

print()

print("History\n")

for item in session.history:

    print(item)

print()

print("Notes\n")

for item in session.notes:

    print(item)

print()

print("All Sessions\n")

for s in manager.list_sessions():

    print(s.session_id, s.project, s.is_active)