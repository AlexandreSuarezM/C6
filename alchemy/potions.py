
'both work from alchemy.elements absolute improt'
'.elements relative to the folder '
'fstring was ok too f"string {variables}"'
'can have multiple init files'
'relative come from the foder call'
'global imports come from the outher init'
'. .. position relative to the package moves packages'
'each .py is  a module and can be imported if its on sys.path'
'thats why i acces it via absolute and not relative'


from alchemy.elements import create_air, create_earth
from elements import create_fire, create_water

def healing_potion():
    cast = "Healing potion brewed with "
    cast += create_earth()
    cast +=" and "
    cast += create_air()
    return cast 
def strength_potion():
    return f"trength potion brewed with {create_fire()} and {create_water()}"
    