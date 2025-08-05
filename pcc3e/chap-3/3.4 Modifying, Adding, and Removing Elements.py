
dinner_invites=['Riley', 'Connor', 'Nmagu']
print(dinner_invites)
message=f"you're invited to dinner ,{dinner_invites[0]}!"
print(message)
print(f"you're invited to dinner, {dinner_invites[1]}!")
print(f"you're invited to dinner, {dinner_invites[2]}!")
print(dinner_invites[2])
cancelled=dinner_invites[2]
dinner_invites.remove(cancelled)
dinner_invites.insert(2, 'julius')
print(f"you're invited to dinner, {dinner_invites[0]}!")
print(f"you're invited to dinner, {dinner_invites[1]}!")
print(f"you're invited to dinner, {dinner_invites[2]}!")
print(cancelled)
#3-6
print("We found a bigger table, more invites otw!")
dinner_invites.insert(0, 'biden')
dinner_invites.insert(2, 'trump')
dinner_invites.append('hillary')
print(f"you're invited to dinner, {dinner_invites[0]}!")
print(f"you're invited to dinner, {dinner_invites[1]}!")
print(f"you're invited to dinner, {dinner_invites[2]}!")
print(f"you're invited to dinner, {dinner_invites[3]}!")
print(f"you're invited to dinner, {dinner_invites[4]}!")
print(f"you're invited to dinner, {dinner_invites[5]}!")
#3-7
print("table isn't coming in time, only two people can come")
print(dinner_invites)
biden=dinner_invites.pop(0)
riley=dinner_invites.pop(0)
trump=dinner_invites.pop(0)
connor=dinner_invites.pop(0)
print(f"sorry, youre no longer invites, {biden}!")
print(f"sorry, youre no longer invites, {riley}!")
print(f"sorry, begone {connor}!")
print(f"sorry, begone {trump}!")
print(f"you're still invited, {dinner_invites[0]}!")
print(f"you're still invited, {dinner_invites[1]}!")
del dinner_invites[0]
del dinner_invites[0]
print(dinner_invites)