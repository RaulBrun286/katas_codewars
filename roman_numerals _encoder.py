def solution(n):
    
    number_list = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    romans = {1000 : 'M', 900 : 'CM', 500 : 'D', 400 : 'CD', 100 : 'C', 90 : 'XC', 
              50 : 'L', 40 : 'XL', 10 : 'X', 9 : 'IX', 5 : 'V', 4 : 'IV', 1 : 'I'}
    
    restant_number = n
    roman_number = ""
    
    for number in number_list:
        roman_number += romans[number] * (restant_number//number)
        restant_number = restant_number % number
    return roman_number