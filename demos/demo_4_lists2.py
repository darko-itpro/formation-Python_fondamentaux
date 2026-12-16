
camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]

print("Arthur" in camelot)

print(camelot[-1])

print(  camelot[1:4]  )
print(  camelot[1:10]  )
print(  camelot[10:40]  )

print(  camelot[:2]  )
print( camelot[-2:] )

print(  camelot[::2]  )
print(  camelot[4:1:-1]  )
print(  camelot[::-1]  )
print(camelot)

camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]

print( camelot[0:2] )
print( camelot[2:4] )

camelot = ["Arthur", "Merlin"]

print("-----")
print( camelot )
camelot.append("Robin")
print( camelot )
print( camelot.pop()  )
print( camelot )

print( camelot.pop(0)  )
print( camelot )

camelot = ["Arthur", "Merlin", "Lancelot"]
print( camelot.insert(1, "Robin") )
print( camelot )
