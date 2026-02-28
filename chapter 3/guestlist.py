#3.4 guest list
invitation = ['biggie smalls', 'tupac', 'albert einstein', 'isaac newton']
print(invitation)

message1 = f"{invitation[0].title()} you are invited to dinner."
message2 = f"{invitation[1].title()} you are invited to dinner."
message3 = f"{invitation[2].title()} you are invited to dinner."
message4 = f"{invitation[3].title()} you are invited to dinner."

print(message1)
print(message2)
print(message3)
print(message4)

#3.5 changing guest list
print(f"{invitation[0]} cant make it to dinner.")

invitation[0] = 'cooper'
print(invitation)

print(f"{invitation[0]} is now invited to dinner")
print(f"{invitation[1]} is now invited to dinner")
print(f"{invitation[2]} is now invited to dinner")

#3.6 more guests
print("The host has found a bigger dinner table")

new_invite = invitation.insert(0, 'layla')
new_invite = invitation.insert(2, 'alicia')
print(invitation)

new_invite1 = invitation.append('gramps')
print(invitation)

invite_message = f"{invitation[0].title()} is invited to dinner."
invite_message = f"{invitation[1].title()} is invited to dinner."
invite_message = f"{invitation[2].title()} is invited to dinner."
invite_message = f"{invitation[3].title()} is invited to dinner."
invite_message = f"{invitation[4].title()} is invited to dinner."

#3.7 shrinkin guest list
print("Unfortanatly I can only invite two people to dinner.")

remove_guest = invitation.pop()
print(f"sorry {remove_guest} you are not invited anymore.")
remove_guest = invitation.pop()
print(f"sorry {remove_guest} you are not invited anymore.")
remove_guest = invitation.pop()
print(f"sorry {remove_guest} you are not invited anymore.")
remove_guest = invitation.pop()
print(f"sorry {remove_guest} you are not invited anymore.")

new_message = f"{invitation[0]} you are still invited to dinner"
new_message = f"{invitation[1]} you are still invited to dinner"
print(invitation)

del invitation[0]
print(invitation)

del invitation[0]
print(invitation)

print(f"{len(invitation)} people are invited to dinner.")

#seperate content
cities = ["new york", "san fransisco", "los angeles", "fairfield"]

print("Original list:", cities)
print("Aplhabtical order:", sorted(cities))

cities.reverse()
print("Reversed list:", cities)

cities.sort()
print("First sort()", cities)

cities.sort(reverse=True)
print("Reversed sorted:", cities)

#2500 operations with sets
#set identities
#cartesion product

#set operations
name_set = set(['eric', 'layla', 'alicia', 'gramps'])
print(name_set)    
#set operations
name_set.add('cooper')
print(name_set) 
name_set.remove('eric')
print(name_set)