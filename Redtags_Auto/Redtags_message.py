import Red_tags as RD

went_through = "NBC,PEACOCK, TELEMUNDO, Telemundo Subnetwork"

destinations = went_through.split(",")
accepted_destinations =[]
for destination in destinations:
    accepted_destinations.append(destination.strip())

print("1. All Destinations\n2. English Destinations\n3. Hispanic Destinations")
user_input=int(input("Enter the your choice 1 , 2 , 3: "))

if user_input == 1:
    RD.all_destiantions(accepted_destinations)
elif user_input ==2:
    RD.eng_destination(accepted_destinations)
elif user_input ==3:
    RD.hisp_destination(accepted_destinations)
else:
    print("Enter the Right input")


