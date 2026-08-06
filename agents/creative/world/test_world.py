from world.world_builder import WorldBuilder

builder = WorldBuilder()

world = builder.create_world("Aetheria")

world.continents.append("Eldoria")

world.kingdoms.append("Silver Kingdom")

world.cities.append("Lumina")

world.magic_systems.append("Elemental Magic")

world.languages.append("Ancient Tongue")

print(builder.list_worlds())

print(builder.get_world("Aetheria"))