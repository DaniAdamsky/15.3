cities = {
    "Tokyo": {"language": "Japanese", "population": 37_400_000, "size": 2194, "country": "Japan"},
    "Paris": {"language": "French", "population": 2_140_000, "size": 105, "country": "France"},
    "New York": {"language": "English", "population": 8_419_000, "size": 783, "country": "USA"},
    "London": {"language": "English", "population": 8_982_000, "size": 1572, "country": "UK"},
    "Madrid": {"language": "Spanish", "population": 3_223_000, "size": 604, "country": "Spain"},
    "Rome": {"language": "Italian", "population": 2_873_000, "size": 1285, "country": "Italy"}
}

"""-> ["Paris", "Rome", "Madrid", "New York", "London", "Tokyo"]
(sorted by population from small to big)"""

def get_population(item):
    return item[1]["population"]

def get_cities_sorted_by_population(cities: dict) -> list:
    """:param cities: {
        <city_name>: {
            "language": <language>,
            "population": <population>,
            "size": <city_area_km2>,
            "country": <country>
        }
    }
    :return: list of city names sorted by population (small → big)"""
    cities_sorted = dict(reversed(sorted(cities.items(),key=get_population)))
    cities1 = []
    for key, value in cities_sorted.items():
        cities1.append(key)
    return cities1
print(get_cities_sorted_by_population(cities))
pass


