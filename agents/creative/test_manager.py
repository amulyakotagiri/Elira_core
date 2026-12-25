from creative_manager import CreativeManager


manager = CreativeManager()

manager.create_project("ELIRA Novel", "Fantasy")
manager.create_project("Python Blog", "Education")
manager.create_project("AI Course", "Technology")

print(manager.list_projects())