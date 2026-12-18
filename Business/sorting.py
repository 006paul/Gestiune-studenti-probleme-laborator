def generic_sort(items, algorithm, key=None, reverse=False, cmp=None):
    """Returneaza o copie sortata folosind insertion sort sau comb sort
    :param key: extrage valoarea comparata
    :param reverse: True: inverseaza ordinea rezultatului
    :param cmp: este o functie optionala care compara doua valori extrase si intoarce un numar negativ, zero sau pozitiv
    """
    result = list(items)
    key = key or (lambda item: item)

    def compare(first, second):
        first_value = key(first)
        second_value = key(second)

        if cmp is not None:
            comparison = cmp(first_value, second_value)
        else:
            comparison = (first_value > second_value) - (first_value < second_value)

        comparison = (comparison > 0) - (comparison < 0)
        return -comparison if reverse else comparison

    algorithm = algorithm.lower()

    if algorithm == "insertion":
        for index in range(1, len(result)):
            current = result[index]
            position = index - 1

            while position >= 0 and compare(result[position], current) > 0:
                result[position + 1] = result[position]
                position -= 1

            result[position + 1] = current

    elif algorithm == "comb":
        gap = len(result)
        shrink_factor = 1.3
        swapped = True

        while gap > 1 or swapped:
            gap = max(1, int(gap / shrink_factor))
            swapped = False

            for index in range(len(result) - gap):
                other_index = index + gap
                if compare(result[index], result[other_index]) > 0:
                    result[index], result[other_index] = result[other_index], result[index]
                    swapped = True

    else:
        raise ValueError("Algoritmul trebuie sa fie 'insertion' sau 'comb'")

    return result
