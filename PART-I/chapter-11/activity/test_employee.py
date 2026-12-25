from employee import Employee

def test_give_default_raise():
    """Do default salary can give you like '5000'?"""
    salary = Employee('lee', 'adonis', 15000)
    salary.give_raise()
    assert salary.annual_salary == 20000
    
def test_give_custom_raise():
    salary = Employee('lee', 'adonis', 15000)
    salary.give_raise(10000)
    assert salary.annual_salary == 25000
    