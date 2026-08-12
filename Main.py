meme_dict = {
    'LOL' : 'Laugh out loud (a response to something funny)',
    'CRINGE' : 'something weird or embarrassing',
    'ROFL' : 'Rolling on the floor laughing (a response to a joke)',
    'SHEESH' : 'slight disapproval',
    'CREEPY' : 'scary, ominous',
    'TO AGGRO' : 'to get aggressive/angry'
            }
word = input("Type in a word you don't understand (use all capital letters!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
   Print('Even the meme dict doesn't know that word')
