camelot = {"king":"Arthur", "wizard":"Merlin"}
print(len(camelot))

print(  "king" in camelot  )

print( camelot["king"] )
#print( camelot["queen"] )

camelot["king"] = "Pendragon"
print(camelot)

camelot['queen'] = "Gueniever"
print(camelot)

camelot["knights"] = ["Lancelot"]
print(camelot)
print(  camelot["knights"][0]  )

del camelot["knights"]
print(camelot)
