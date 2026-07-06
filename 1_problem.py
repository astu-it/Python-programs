def first_no_repeating_character(s):
    count_dict={}
    s = str(s)
    for char in s:
        
        count_dict[char] = count_dict.get(char, 0)+1
        return count_dict
    
    for i in count_dict:
          if count_dict.values==1:
                return count_dict[i]



print(first_no_repeating_character("loveleetcode"))