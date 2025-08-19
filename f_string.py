# old method of string formattion
strin_g = "my name is {} and i am from {}"
name = "faisal"
country = "pakistan"
strin_g = strin_g.format(name,country)
print(strin_g)

# old technique to solve problem
strin_g1 = "this is {1} and country is {0}"
strin_g1 = strin_g1.format(country,name)
print(strin_g1)

# f_string (f" ")formating method
strin_g2 = f"my name is {name} and i am from {country}"
print(strin_g1)

print(f"{2*10}")
print(f"my name is {2*3} and i am from {5+10}")

