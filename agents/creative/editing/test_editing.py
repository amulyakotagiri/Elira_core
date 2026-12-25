from editing.structural_editor import StructuralEditor
from editing.developmental_editor import DevelopmentalEditor
from editing.line_editor import LineEditor
from editing.proofreader import Proofreader

text = """
John entered the castle.
The king looked worried.
A storm gathered outside.
"""

print(StructuralEditor().review(text))
print()
print(DevelopmentalEditor().review(text))
print()
print(LineEditor().review(text))
print()
print(Proofreader().review(text))