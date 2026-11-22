"""Reproduce the June reading and audit the key against other telegrams."""

import itertools
import json


SOURCE = 'CEHM, CMXV.34.3344.1, 15 June 1914'
BLOCKS = (
    (99, 16, 85, 66, 61, 55, 24, 87, 96, 28, 12, 66, 34, 94),
    (61, 96, 84, 20, 16, 28, 39, 12, 33, 16, 37, 96, 31),
    (50, 62, 51, 67, 95, 36, 85),
    (32, 12, 82, 15, 66, 14, 67, 99, 10, 85, 65, 12, 22, 92, 36, 16, 21),
)
PENCIL_CRIBS = (
    (0, 3, 'ACOMPAÑEAUD'),
    # The pencil normalized the final A. The next cipher group is 39 (T).
    (1, 0, 'CAMPAÑ'),
    (2, 0, 'PELIGRO'),
    (3, 0, 'VENGADICHO'),
)
MAY_TELEGRAMS = (
    ('CEHM 13155, CMXV.33.3231.1-2',
     (66, 51, 67, 22, 65, 13, 55, 82, 67, 29, 16, 62, 82),
     'ALING[13]ONI[29]AEN', 'ALINGBONILLAEN'),
    ('CEHM 13156, CMXV.33.3231.2-2, 16 May 1914',
     (66, 51, 67, 22, 15, 63, 85, 22, 17, 29, 96, 11, 25, 24, 85),
     'ALING[63]ONI[29]ACOMO', 'ALINGBONILLACOMO'),
)
MARCH_KEY_CHECKS = (
    ((51, 17, 13, 92, 36, 39, 66, 14, 12, 22), 'LIBER[39]ADEN', 'LIBERTADEN'),
    ((31, 66, 13, 92, 31, 34, 20, 66, 36, 96, 14, 92, 36, 55),
     '[31]ABE[31]UPARADERO', 'SABESUPARADERO'),
)
MARCH_BLOCKS = (
    ((66, 31, 34, 52, 39, 25, 64, 16, 13, 16, 34, 69, 92), 'ASUNTODABAUCHE'),
    ((62, 31, 92, 97, 52, 64, 17, 32, 67, 64, 34, 85, 98, 34, 62), 'ESEINDIVIDUOFUE'),
    (MARCH_KEY_CHECKS[0][0], 'LIBERTADEN'),
    (MARCH_KEY_CHECKS[1][0], 'SABESUPARADERO'),
    ((25, 98, 97, 61, 17, 16, 51), 'OFICIAL'),
    ((31, 17, 55, 52, 30, 51, 67, 13, 62, 36, 39, 66, 14, 64, 92), 'SIONYLIBERTADDE'),
    ((67, 52, 14, 97, 32, 17, 64, 34, 25, 50, 85, 36), 'INDIVIDUOPOR'),
)

# Word divisions are editorial. Each entry gives the number of written groups,
# the spelling used for filing, and the reason if the word is counted as a hole.
JUNE_WORDS = (
    ((3, 'Chao', 'CAO with 99=C and CHAO with 99=CH.'),
     (8, 'acompañe', None), (1, 'a', None), (2, 'Ud.', None)),
    ((6, 'campaña', 'The cipher gives CAMPAÑ. The final A is supplied by the pencil note.'),
     (7, 'Terrazas', 'Proposed from TE[33]A[37]AS. The values of 33 and 37 remain open.')),
    ((7, 'peligro', None),),
    ((5, 'venga', None), (5, 'dicho', None), (7, 'general', None)),
)
MARCH_WORDS = (
    ((6, 'asunto', None), (2, 'de', 'The cipher gives DA.'),
     (5, 'Bauche', None)),
    ((3, 'ese', None), (9, 'individuo', None), (3, 'fue', None)),
    ((8, 'libertad', None), (2, 'en', None)),
    ((4, 'sabe', None), (2, 'su', None), (8, 'paradero', None)),
    ((7, 'oficialmente', None),),
    ((4, 'prisión', None), (1, 'y', None), (8, 'libertad', None),
     (2, 'de', None)),
    ((9, 'individuo', None), (3, 'por', None)),
)


def align_cribs():
    key = {}
    for block, start, text in PENCIL_CRIBS:
        codes = BLOCKS[block][start:start + len(text)]
        for code, letter in zip(codes, text, strict=True):
            if key.setdefault(code, letter) != letter:
                raise ValueError(f'Inconsistent crib for number {code}')
    return key


def digit_families(key):
    """Join rows with at least one shared column and no contradictory columns."""
    rows = {code // 10 for code in key}
    tables = {row: {code % 10: letter for code, letter in key.items() if code // 10 == row}
              for row in rows}
    adjacency = {row: set() for row in rows}
    agreements = []
    for first, second in itertools.combinations(sorted(rows), 2):
        left, right = tables[first], tables[second]
        overlap = left.keys() & right.keys()
        if overlap and all(left[column] == right[column] for column in overlap):
            adjacency[first].add(second)
            adjacency[second].add(first)
            agreements.append((first, second, sorted(overlap)))
    unvisited = set(rows)
    families = []
    while unvisited:
        family = {min(unvisited)}
        frontier = set(family)
        while frontier:
            row = frontier.pop()
            new = adjacency[row] - family
            frontier.update(new)
            family.update(new)
        unvisited.difference_update(family)
        # Transitive agreements must never hide a conflicting third row.
        combined = {}
        for row in family:
            for column, letter in tables[row].items():
                if combined.setdefault(column, letter) != letter:
                    raise ValueError(f'Conflicting values in row family {family}')
        families.append((sorted(family), combined))
    return families, agreements


def project_key(families):
    return {10 * row + column: letter for rows, columns in families
            for row in rows for column, letter in columns.items()}


def decode_block(block, key):
    return ''.join(key.get(code, f'[{code}]') for code in block)


def test_known_predictions(key, families):
    results = {}
    for code, letter in sorted(key.items()):
        reduced = {k: v for k, v in key.items() if k != code}
        fitted, _ = digit_families(reduced)
        predicted = project_key(fitted).get(code)
        rows = next(group for group, _ in families if code // 10 in group)
        supported = any(other != code and other % 10 == code % 10 and other // 10 in rows for other in key)
        if supported:
            results[code] = {'observed': letter, 'predicted_without_code': predicted}
    return results


def audit_words(blocks, word_divisions, key, comparison_key, comparison_label):
    records = []
    for run, (block, words) in enumerate(zip(blocks, word_divisions, strict=True), 1):
        start = 0
        for width, word, hole in words:
            codes = block[start:start + width]
            if len(codes) != width:
                raise ValueError(f'Invalid word span in run {run}: {word}')
            start += width
            records.append({
                'run': run, 'cipher': codes, 'word': word,
                'literal_output': decode_block(codes, key),
                comparison_label: decode_block(codes, comparison_key),
                'hole': hole,
            })
        if start != len(block):
            raise ValueError(f'Word spans do not cover run {run}')
    return records


def main():
    literal = align_cribs()
    families, agreements = digit_families(literal)
    projected = project_key(families)
    predicted_values = {code: letter for code, letter in sorted(projected.items())
                        if code not in literal and any(code in block for block in BLOCKS)}
    validation = test_known_predictions(literal, families)
    assert all(item['observed'] == item['predicted_without_code'] for item in validation.values())
    total = sum(map(len, BLOCKS))
    cribbed = sum(len(phrase) for _, _, phrase in PENCIL_CRIBS)
    direct = sum(code in literal for block in BLOCKS for code in block)
    projected_count = sum(code in projected for block in BLOCKS for code in block)
    bonilla_values = {13: 'B', 63: 'B', 29: 'LL'}
    may_key = projected | bonilla_values
    may_checks = []
    for source, codes, expected_partial, expected_full in MAY_TELEGRAMS:
        partial = decode_block(codes, projected)
        full = decode_block(codes, may_key)
        assert (partial, full) == (expected_partial, expected_full)
        may_checks.append({
            'source': source,
            'cipher': codes,
            'output_from_june_pencil_and_grid': partial,
            'positions_read_before_name_completion': sum(code in projected for code in codes),
            'completion_with_bonilla_values': full,
        })

    march_values = {31: 'S', 39: 'T'}
    verified = may_key | march_values
    march_checks = []
    for codes, expected_partial, expected_full in MARCH_KEY_CHECKS:
        partial = decode_block(codes, may_key)
        full = decode_block(codes, verified)
        assert (partial, full) == (expected_partial, expected_full)
        march_checks.append({'cipher': codes, 'before_march_values': partial, 'after_march_values': full})

    decoded = [decode_block(block, verified) for block in BLOCKS]
    assert decoded == ['CAOACOMPAÑEAUD', 'CAMPAÑTE[33]A[37]AS', 'PELIGRO', 'VENGADICHOGENERAL']
    march_reading_values = {30: 'Y', 69: 'CH', 98: 'F'}
    march_key = verified | march_reading_values
    march_blocks = []
    for codes, expected in MARCH_BLOCKS:
        decoded_block = decode_block(codes, march_key)
        assert decoded_block == expected
        march_blocks.append({'cipher': codes, 'output': decoded_block})
    surname_values = {33: 'RR', 37: 'Z'}
    digraph_model = project_key(digit_families(literal | bonilla_values | march_values | {
        30: 'Y', 69: 'CH', 98: 'F', 99: 'CH',
    })[0])
    first_row = [digraph_model[10 + column] for column in range(10)]
    assert set(first_row) == set(('A', 'B', 'C', 'CH', 'D', 'E', 'F', 'G', 'H', 'I'))
    alternate = verified | {99: 'CH'}
    assert all(decode_block(block, alternate) == decode_block(block, digraph_model)
               for block in BLOCKS)
    june_words = audit_words(BLOCKS, JUNE_WORDS, verified, alternate, 'output_if_99_is_CH')
    march_words = audit_words(
        [block for block, _ in MARCH_BLOCKS], MARCH_WORDS, march_key, may_key,
        'output_before_march_values',
    )
    june_codes = sorted({code for block in BLOCKS for code in block})
    june_evidence = {}
    for code in june_codes:
        if code == 99:
            origin = 'pencil under the DICHO alignment, with an alternate grid reading'
        elif code in literal:
            origin = 'June pencil'
        elif code in projected:
            origin = 'projected from the June grid'
        elif code in bonilla_values:
            origin = 'inferred from the May telegrams'
        elif code in march_values:
            origin = 'inferred from the March telegram'
        else:
            origin = 'unresolved'
        june_evidence[code] = {
            'value': verified.get(code),
            'basis': origin,
            'occurrences': sum(block.count(code) for block in BLOCKS),
        }
    june_evidence[99]['alternate_value'] = 'CH'
    result = {
        'source': SOURCE,
        'cipher_blocks': BLOCKS,
        'cribs_as_block_offset_phrase': PENCIL_CRIBS,
        'pencil_key': dict(sorted(literal.items())),
        'row_families_and_known_columns': families,
        'row_pairs_and_confirmed_columns': agreements,
        'pencil_only_output': [decode_block(block, literal) for block in BLOCKS],
        'projected_output': [decode_block(block, projected) for block in BLOCKS],
        'projected_values_used_in_telegram': predicted_values,
        'leave_one_code_out': validation,
        'total_cipher_positions': total,
        'positions_aligned_to_pencil': cribbed,
        'positions_read_using_pencil_only': direct,
        'positions_read_after_grid_projection': projected_count,
        'independent_may_telegrams': may_checks,
        'values_from_repeated_bonilla_reading': bonilla_values,
        'independent_march_telegram': {
            'source': 'CEHM 13105, CMXV.31.3092.3-6, 3 March 1914',
            'test_type': 'Partial reading before March additions and consistency check after them.',
            'checks': march_checks,
            'values_from_march_reading': march_values,
            'other_values_for_the_march_text': march_reading_values,
            'full_coded_text': march_blocks,
        },
        'verified_key': dict(sorted(verified.items())),
        'verified_output': decoded,
        'positions_read_after_archival_checks': sum(code in verified for block in BLOCKS for code in block),
        'unresolved_june_values': sorted({code for block in BLOCKS for code in block if code not in verified}),
        'june_group_evidence': june_evidence,
        'word_counts': {
            'june': {
                'total': len(june_words),
                'sure_with_preferred_reading': sum(word['hole'] is None for word in june_words),
                'sure_under_both_99_readings': sum(
                    word['hole'] is None and word['literal_output'] == word['output_if_99_is_CH']
                    for word in june_words
                ),
                'words': june_words,
            },
            'march': {
                'total': len(march_words),
                'sure_under_march_fitted_key': sum(word['hole'] is None for word in march_words),
                'sure_before_march_values': sum(
                    word['hole'] is None and word['literal_output'] == word['output_before_march_values']
                    for word in march_words
                ),
                'words': march_words,
            },
        },
        'surname_hypothesis': {
            'assumed_values': surname_values,
            'output': decode_block(BLOCKS[1], verified | surname_values),
        },
        'digraph_model': {
            'first_row': first_row,
            'output_if_99_is_CH': [decode_block(block, digraph_model) for block in BLOCKS],
        },
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
