def get_num_words(path):
    with open(path) as f:
        return len(f.read().split())
    
def get_number_character(path):
    with open(path) as f:
        text = f.read().lower()
        dictory = {}
        for i in text:
            if i in dictory:
                dictory[i] += 1
            else:
                dictory[i] = 1
        return dictory
    
def sorting(listing):
    list = []
    for i in listing.keys():
        count = listing[i]
        list.insert(len(list), {"char": i, "count": count})
    list.sort(reverse=True, key=sort_on)
    return list

def sort_on(list):
    return list["count"]