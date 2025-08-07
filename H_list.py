# new admission
Ward_4A = ["Bed1: Robert", "Bed2: Fatima", "Bed3: James"]
Ward_4A.append ( "Bed5: Liam") #assing a new bed at the end
Ward_4A.insert(5, "Bed: Sarah")#Inaert at the end 

print("ward 4A after insertion:",  Ward_4A)

#discharging a patient
discharged = Ward_4A.pop (1)
print (f"Discharged: {discharged} - Remaining: {Ward_4A}" )

# discharge last 2
discharged2 = Ward_4A.pop (-1)
print (f"Discharged2: {discharged} - Remaining: {Ward_4A}" )
