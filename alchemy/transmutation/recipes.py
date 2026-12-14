from elements import create_fire
from ..potions import strength_potion 
from alchemy.elements import create_air

def lead_to_gold():
    return f"Recipe transmuting Lead toGold:brew {create_air()} and {strength_potion()} mixed with {create_fire()}"
