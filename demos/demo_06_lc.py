camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]

print( [name.upper() for name in camelot ] )
print( [len(name) for name in camelot ] )


camelot = [("Arthur", "king"), ("Merlin", "wizard"),
           ("Lancelot", "knight"), ("Robin", "knight"),
           ("Perceval", "knight"), ("Karadoc", "knight")]

print( [peon for peon in camelot if peon[1] != "wizard"] )
print( [name for name, job in camelot if job != "wizard"] )
