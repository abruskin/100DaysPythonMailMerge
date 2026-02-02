

#for each name in invited_names.txt
with open("./Input/Names/invited_names.txt", mode="r") as names:
    name_list=names.readlines()
    print(name_list)
#Replace the [name] placeholder with the actual name.

for name in name_list:
    with open("./Input/Letters/starting_letter.txt", mode="r") as source:
        source_content = source.readlines()

    doc_title = name.strip()+"_letter"
    new_first_line=source_content[0].replace("[name]", name.strip())

    source_content[0] = new_first_line

    with open(f"./Output/ReadyToSend/{doc_title}.txt", mode="w") as invite:
        invite.writelines(source_content)

#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp