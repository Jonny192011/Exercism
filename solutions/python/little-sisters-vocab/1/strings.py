"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word):
    return 'un' + str(word)


    


def make_word_groups(vocab_words):
    seperator = ' :: ' + vocab_words[0]
    return seperator.join(vocab_words[0:])



def remove_suffix_ness(word):
    if 'iness' in word:
        word = word.replace('iness', 'y')
    if 'ness' in word and not 'iness' in word:
        word = word.replace('ness', '')
    return word


def adjective_to_verb(sentence, index):
    list = sentence.split()
    if '.'in str(list[index]):
        return list[index].replace('.','en')
    else:
        return list[index] +'en'
 
        
    

