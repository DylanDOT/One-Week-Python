tweet = input('Tweet here: ')
tweet_ = len(tweet)

if tweet_ <= 140:
    print(f'{tweet} is a valid tweet!')
else:
    print(f'{tweet} is not a valid tweet!')