"""Python Challenge 3 | Midnight Line sightings

Each entry in train_ids is one sighting of a train.
Return a dictionary where each key is a train ID and its value is the
number of times that train was seen. Include trains seen only once.

Example: [4, 2, 4, 7, 4, 2] -> {4: 3, 2: 2, 7: 1}
Key order doesn't matter. An empty list should give you {}.

Practice with a regular dictionary. Save and run this file to check your work.
"""


def count_sightings(train_ids):
    # Replace pass with your code.
    pass


if __name__ == "__main__":
    cases = [
        ([4, 2, 4, 7, 4, 2], {4: 3, 2: 2, 7: 1}),
        ([9, 9, 9], {9: 3}),
        ([1, 5, 8], {1: 1, 5: 1, 8: 1}),
        ([], {}),
    ]
    for ids, expected in cases:
        actual = count_sightings(ids)
        if actual != expected:
            print(f"Input:    {ids}")
            print(f"Expected: {expected}")
            print(f"Got:      {actual}")
            break
    else:
        print("All four tests passed!")
