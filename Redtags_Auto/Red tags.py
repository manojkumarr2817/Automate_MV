total_destinations=['NBC', 'OXYGEN', 'BRAVO', 
              'NBC CABLE NEWS', 'NBCU ELN', 'NBCU Local', 
              'PEACOCK', 'PEACOCK HISPANIC','TELEMUNDO', 
              'Telemundo Subnetwork' ,'Universo']


english_destinations = ['NBC', 'OXYGEN', 'BRAVO', 
                       'NBC CABLE NEWS', 'NBCU ELN', 'NBCU Local', 
                       'PEACOCK',]

hispanic_destination = ['PEACOCK HISPANIC','TELEMUNDO', 
                        'Telemundo Subnetwork' ,'Universo']


def all_destiantions(*args):
    alldes = total_destinations[:]
    red_tags= list( set(alldes) - set(*args) )
    red_tags_message = ", ".join(red_tags)
    print(f"Hi,\nNBCU has confirmed that this category is not reviewed by {red_tags_message}.\nThank you!")


def eng_destination(*args):
    alldes = english_destinations[:]
    red_tags= list( set(alldes) - set(*args) )
    red_tags_message = ", ".join(red_tags)
    print(f"Hi,\nNBCU has confirmed that this category is not reviewed by {red_tags_message}.\nThank you!")

def hisp_destination():
    alldes = hisp_destination[:]
    red_tags= list( set(alldes) - set(*args) )
    red_tags_message = ", ".join(red_tags)
    print(f"Hi,\nNBCU has confirmed that this category is not reviewed by {red_tags_message}.\nThank you!")


went_through = 'PEACOCK HISPANIC,TELEMUNDO,Telemundo Subnetwork,Universo'
accepted_destinations = went_through.split(",")

