from config import num_days

# Zamknięcia oddziału
closed_days = [4, 5, 6]
no_night_days = [3]

# Prośby personalne
requests = {
    "Lucyna": {"preferred_shift": {15: "N", 17: "N", 21: "N", 22: "N", 8: "D", 13: "D"},
               "days_off": [20, 23]},
    "Ewa": {"preferred_shift": {1: "N", 15: "N", 21: "N", 29: "N", 10: "D", 13: "D"},
        "days_off": [3, 7, 14, 18, 19, 28],
        "no_shift_on_weekday": {3: ["D"]}},  # czwartek bez D
    "Iwona":  {"days_off": [13, 16, 28]},
    "Asia":   {"days_off": [1, 3, 8, 10, 21, 25, 27],
               "vacation": list(range(14, 20))},
    "Kasia 2":{"days_off": [24, 25, 26]},
    "Aga":    {"days_off": [27]},
    "Magda": {"vacation": [d for d in range(1, num_days + 1) if d != 3],
           "preferred_shift": {3: "D"}}
}