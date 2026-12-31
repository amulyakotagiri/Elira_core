from creative_memory.memory import Memory
from creative_memory.memory_manager import MemoryManager


manager = MemoryManager()

manager.add_short(

    Memory(

        category="Conversation",

        title="Current Prompt",

        content="Continue Chapter 5"

    )

)

manager.add_long(

    Memory(

        category="Character",

        title="John",

        content="John is afraid of heights.",

        importance=10,

        tags=["John"]

    )

)

manager.add_long(

    Memory(

        category="World",

        title="Lumina",

        content="Lumina is the capital city.",

        importance=5,

        tags=["World"]

    )

)

print()

print("Retrieved Memories\n")

for memory in manager.retrieve("John"):

    print(memory)