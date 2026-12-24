from city_functions import get_city_country

def test_city_country():
    """Do city and country like 'Santiago, Chile' work?"""
    city_country = get_city_country('santiago', 'chile')
    assert city_country == 'Santiago, Chile'
    
def test_city_country_population():
    """Do city and country like 'Santiago, Chile - population 5000000' work?"""
    city_country = get_city_country('santiago', 'chile', 5000000)
    assert city_country == 'Santiago, Chile - population 5000000'