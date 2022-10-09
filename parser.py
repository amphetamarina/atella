import os

sequence = input("Insert sequence:")
tempo = input("Insert tempo:")
synth = input("Insert synth:")
release = 10
parsed_sequence = sequence.replace("T", "B")
print(parsed_sequence)
f = open("output.txt", "w")
f.write(f'use_synth :{synth}\n')

for note in parsed_sequence:
	f.write(f'play :{note}, release: {release} \n')
	f.write(f'sleep {tempo}\n')
f.close()



