filenew=open("Line1.txt","w")
filenew.write("Flowers look beautiful.\nFlowers are the colourful parts of many plants.\nFlowers grow on trees, bushes, and even in the grass.\nBees, butterflies, and birds visit them.\nRose, jasmine, lotus, marigold, and daisy are some popular flowers.\nFlowers are used for decoration, worship and as gifts.\nI like flowers very much.")
filenew.close()

file5=open("Line1.txt","r")
file6=open("Line2.txt","w")
for line in file5.readlines():
    if not(line.startswith("Flowers")):
        print(line)
        file6.write(line)
file5.close()
file6.close()

file6=open("Line.txt")
print(file6.read())
file6.close()