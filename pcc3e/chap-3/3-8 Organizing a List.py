visit=['japan', 'china', 'florida', 'narnia', 'canada']
print(visit)
sorted(visit)
print(visit)
sorted(visit, reverse=True)
print(visit)
visit.reverse()
print(visit)
visit.reverse()
print(visit)
visit.sort()
print(visit)
visit.sort(reverse=True)
print(visit)
print(sorted(visit))
print(sorted(visit, reverse=True))
print(visit)

#3-9
invites=['connor', 'riley', 'nmagu']
print(f"I will be inviting {len(invites)} people to dinner.")

#3-10
animals=['alligator', 'turtle', 'ape', 'heron', 'cheetah', 'lion']
print(animals)
print(animals[0])
print(animals[0].title())
print(animals[3])
print(animals[-1])
message=f"I can take an {animals[2].title()} in a fight bro!"
print(message)
animals[2]='tiger'
print(animals)
animals.append('eagle')
animals.append('antelope')
print(animals)
animals.insert(1, 'zebra')
print(animals)
del animals[1]
popped_animal=animals.pop(1)
message=f"I just ate some {popped_animal}"
print(message)
animals.remove('heron')
print(animals)
too_hot='tiger'
message=f"We won't see a {too_hot} because of how hot it is."
print(message)
animals.remove(too_hot)
print(animals)
animals.sort()
print(animals)
animals.sort(reverse=True)
print(animals)
print(sorted(animals))
print(sorted(animals, reverse=True))
print(animals)
animals.reverse()
print(animals)
animals.reverse()
print(animals)
len(animals)
message=f"We saw {len(animals)} animals at the zoo today."
print(message)
