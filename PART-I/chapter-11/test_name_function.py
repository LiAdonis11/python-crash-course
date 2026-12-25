from name_function import get_formatted_name

def test_first_last_name():
    """Do names like 'Janis Joplin' work?"""
    formatted_name = get_formatted_name('janis', 'joplin')
    assert formatted_name == 'Janis Joplin'

def test_first_last_middle_name():
    """Do names Like 'Gorio Dispo Lucero' work?"""
    formatted_name = get_formatted_name('gorio', 'lucero', 'dispo')
    assert formatted_name == 'Gorio Dispo Lucero'
