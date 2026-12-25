from car import Car

my_subaro = Car('subaro', 'outback', 2019)
print(my_subaro.get_descriptive_name())

my_subaro.odometer_reading = 23
my_subaro.read_odometer()