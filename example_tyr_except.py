def compute_ratios(pairs):
    results = []
    errors = []
    processed_count = 0

    for item in pairs:
        try:
            if not isinstance(item, (tuple, list)) or len(item) != 2:
                raise ValueError('each item must be a 2-element sequence.')
            num = float(item[0])
            den = float(item[1])
            ratio = num/den
        except (ValueError, TypeError, ZeroDivisionError) as exc:
            errors.append(f'Failed on {item!r}: {exc}')
        else:
            results.append(ratio)
        finally:
            processed_count +=1
    return results, errors, processed_count

test = [(1, 2), (5, 8), (10, 4), (15, 7), (8, 24)]
compute_ratios(test)
