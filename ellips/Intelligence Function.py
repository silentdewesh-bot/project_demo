#ignor spce , count vowel , count consonamt, check frequency
def string_inspector(s):
    vowel = "AEIOUaeiou"
    count_vowel = 0
    count_consonant = 0
    frequenct = {}
    ignore_spaec = ""
    for ch in s:
        if ch == " ":
            continue
        ignore_spaec += ch
        if ch.isalpha():
            if ch in vowel:
                count_vowel +=1
            else:
                count_consonant+=1
        if ch in frequenct:
            frequenct[ch] +=1
        else:
            frequenct[ch] = 1
#find moost frequent character with out using max()
    most_frequent_char = None
    highest = 0   
    for key in frequenct:
        if frequenct[key]> highest:
            highest= frequenct[key]
            most_frequent_char= key

    #checking the input is palinsrome is or Not
    is_palindrome = True
    i =0 
    j= len(ignore_spaec) - 1
    while i < j:
        if ignore_spaec[i].lower() != ignore_spaec[j].lower():
            is_palindrome = False
            break
        i +=1
        j-=1
    result = {
        "count_voewl" : count_vowel,
        "count_consonant":count_consonant,
        "most_frequent" : most_frequent_char,
        "palondrome" : is_palindrome
    }
    return result
text = "hello   dewesh what racecar"
print(string_inspector(text))



#remove duplicate find max and min value
def clean_list(data):
    cleaned = []
    total = 0
    max_value=None
    min_value=None
    for num in data:
        if num <0:
            continue
        if num ==0:
            break
        if num not in cleaned:
            cleaned.append(num)
            total +=num

            if max_value is None or num > max_value:
                max_value= num
            if min_value is None or num < min_value:
                min_value=num    
    analyse={
            "max value ":max_value,
            "min value":min_value,
            "total":total
        }   
    return analyse
num = [1,2,34,-3,-2,21,0,]
print(clean_list(num))




# 1
# 2 3
# 4 5 6
# 7 8 9 10

def number_pattern(n):
    ele=1
    for row in range(1 , n+1):
        for col in range(row):
            if ele > n:
                return
            print(ele , end=" ")
            ele +=1
              
        print()
print(number_pattern(10))   


#count even odd , isinstance s , sum of tuple , count vowel in string
def data_precessor(items):
    even_count = 0
    odd_count= 0
    vowel_count= 0
    int_sum=0
    tuple_sum =0
    vowels = "AEIOUaeiou"
    for ele in items:
        if isinstance(ele, int):
            int_sum += ele
            if ele % 2 ==0:
                even_count +=1
            else:
                odd_count +=1
        elif isinstance(ele, str):
            for ch in ele:
                if ch in vowels:
                    vowel_count +=1
        elif isinstance(ele, tuple):
            tuple_sum += sum(ele)
    result = {
        "even_count": even_count,
        "odd_count": odd_count,
        "vowel_count": vowel_count,
        "int_sum": int_sum,
        
        "tuple_sum": tuple_sum
    }
    return result   
data = [12, "hello", (1, 2, 3), 7, "world", (4, 5), 8, "Python"]
print(data_precessor(data))


