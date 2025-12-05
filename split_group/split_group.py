import time

import pandas as pd
import sys


def main(args):
    df = pd.read_csv('data/data.csv', index_col='დასახელება')
    df.fillna(0, inplace=True)
    df.drop(['N', 'გამოყენება (აირჩიეთ ერთ-ერთი)', 'გივი', 'დ.დანელია', 'ანანო', 'ვაშაკიძე', 'ირმა', 'მარიამ გოშაძე', 'გიორგი შუკაკიძე', 'სანდრო ლომიძე', 'რუსუდან მოდებაძე'], axis=1, inplace=True)
    print(df.head())

    employees = df.columns

    first_employee = list(employees)[0]
    other_employees = list(employees)[1:]

    print(first_employee, other_employees)

    permutations = []

    num_choose = len(employees) // 2 - 1
    others_length = len(employees) - 1

    i_to_choose = list(range(num_choose))
    print(i_to_choose)

    while True:
        group_a = {first_employee}
        for i in i_to_choose:
            group_a.add(other_employees[i])
        group_b = set(other_employees) - group_a
        permutations.append([group_a, group_b])

        if i_to_choose == list(range(others_length-num_choose, others_length)):
            break

        for i in range(1, num_choose+1):
            if i_to_choose[-i] < others_length - i:
                i_to_choose[-i] += 1
                for j in range(0, i-1):
                    i_to_choose[-(i-j-1)] = i_to_choose[-(i-j)] + 1
                break

    min_total = None
    min_permutation = None

    for permutation in permutations:
        group_a = list(permutation[0])
        group_b = list(permutation[1])

        total = 0
        for module in df.index:
            group_a_numbers = list(df[group_a].loc[module])
            group_b_numbers = list(df[group_b].loc[module])
            product = 0
            for a in group_a_numbers:
                for b in group_b_numbers:
                    product += a * b
            total += product

        if min_total is None or total < min_total:
            min_total = total
            min_permutation = permutation

    print(min_permutation, min_total)


if __name__ == '__main__':
    main(sys.argv[1:])