aliens=[]
for x in range(30):
    new_alien={'color':'green','points':5,'speed':'slow'}
    aliens.append(new_alien)
# show the number of elements from 0 to 4
print("The aliens from 0 to 4 are:")
print(aliens[0:5])
print("The total number of aliens are "+str(len(aliens)))
for alien in aliens[0:3]:
    if alien['color']=='green':
        alien['color']='yellow'
        alien['points']=10
        alien['speed']='medium'
# Show the first 5 aliens:
for alien in aliens[0:5]:
    print(alien)
    print("These are the list of aliens in now after changed.")