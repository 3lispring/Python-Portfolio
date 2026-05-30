import webbrowser

#list(form spreadsheet)
species_list = [
    "Cadoceras bathomphalum",
    "Cadoceras kialagvikense",
    "Cadoceras stenoloboide"
]

common_name_list = [
    "Ammonite Fossil",
    "Ammonite Fossil",
    "Ammonite Fossil"
]

diet_list = [
    "carnivore",
    "carnivore",
    "carnivore"
]

motility_list = [
    "mobile",
    "mobile",
    "mobile"
]

vision_list = [
    "unknown",
    "unknown",
    "unknown"
]

region_list = [
    "alaska",
    "alaska",
    "alaska"
]

image_list = [
    "https://www.usgs.gov/media/images/fossil-ammonite",
    "https://www.usgs.gov/media/images/placenticeras-meeki-ammonite-specimen",
    "https://www.usgs.gov/media/images/illustrations-four-cretaceous-ammonites"
]



def find_fossil(diet, motility, vision, region):
    matches = []

    for i in range(len(species_list)):
        if (diet_list[i] == diet and
        motility_list[i] == motility and
        vision_list[i] == vision and
        region_list[i] == region):
            matches.append(i)

    return matches

while True:
    print()
    print("Fossil Identifier")

    diet = input("Enter diet: ").lower()
    motility = input("Enter motility: ").lower()
    vision = input("Enter vision: ").lower()
    region = input("Enter region: ").lower()

    results = find_fossil(diet, motility, vision, region)

    if results:
        print()
        print("Possible fossils: ")
        for i in results:
            print("-", common_name_list[1], "(", species_list[1], ")")
            webbrowser.open(image_list[i])

    else:
        print("No match found.")
        again = input ("Try Again? (yes/no): ").lower()
        if again == "yes":
            continue
        else:
            print("Goodbye!")
        break




#Website Name: U.S. Geological Survey
#Author: U.S. Geological Survey
#Article Name: Fossil Ammonite
#Date: n.d. (accessed April 2026)


#Website Name: U.S. Geological Survey
#Author: U.S. Geological Survey
#Article Name: Placenticeras meeki ammonite specimen
#Date: n.d. (accessed April 2026)
#URL:https://www.usgs.gov/media/images/placenticeras-meeki-ammonite-specimen


#Website name: U.S. Geological Survey
#Author: U.S. Geological Survey
#Article name: Illustrations of four Cretaceous ammonites
#date: n.d.
#Url: https://www.usgs.gov/media/images/illustrations-four-cretaceous-ammonites
