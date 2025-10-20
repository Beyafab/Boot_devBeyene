def remove_duplicates(spells):
    track=set()
    listss=[]
    for spell in spells:
        if spell not in track:
            track.add(spell)
            listss.append(spell)
    return listss
