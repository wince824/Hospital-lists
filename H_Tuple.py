#Emergency exit locations for floor 1 and 2 
emergency_exits = (
("Main Lobby", 1, 12.5),
("ER Back", 1, 87.3),
("ICU wing", 3, 45.0),
)

 #Access data
print ("Exit near ICU:", emergency_exits[2][0])
print ("Exit near lobby:", emergency_exits[0][0])

# Try to modify (will fail)
try:
    emergency_exits[1] = ("Lab Zone", 2, 33.1)
except TypeError as e:
    print("Security Alert! ", e) 
    # Output: 'tuple' object does not support item assignment