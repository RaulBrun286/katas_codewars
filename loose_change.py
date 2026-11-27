def loose_change(cents):
    
    if cents < 0:
        return {'Nickels': 0, 'Pennies': 0, 'Dimes': 0, 'Quarters': 0}
    list_coins = [25, 10, 5, 1]
    change = []
    restant_coins = cents
    for coin in list_coins:
        change.append(restant_coins // coin)
        restant_coins = restant_coins % coin
    
    coins = {'Nickels': change[2], 'Pennies': change[3], 'Dimes': change[1], 'Quarters': change[0]}
    return coins

if __name__ == "__main__":
    assert loose_change(29) == {'Nickels': 0, 'Pennies': 4, 'Dimes': 0, 'Quarters': 1}
    assert loose_change(91) == {'Nickels': 1, 'Pennies': 1, 'Dimes': 1, 'Quarters': 3}
    assert loose_change(0) == {'Nickels': 0, 'Pennies': 0, 'Dimes': 0, 'Quarters': 0}
    assert loose_change(-2) == {'Nickels': 0, 'Pennies': 0, 'Dimes': 0, 'Quarters': 0}
    assert loose_change(3.9) == {'Nickels': 0, 'Pennies': 3, 'Dimes': 0, 'Quarters': 0}