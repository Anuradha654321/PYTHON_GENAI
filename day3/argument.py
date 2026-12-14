# argument
# required argument
# default argument
# variable length argument
# keyword argument
# positional argument
# examples of each type of argument
# required argument example
def required_arg_example(a, b):
    return a + b

# default argument example
def default_arg_example(a, b=5):
    return a + b

# variable length argument example
def variable_length_arg_example(*args):
    return sum(args)

# keyword argument example
def keyword_arg_example(a, b):
    return a + b

# positional argument example
def positional_arg_example(a, b):
    return a + b

# examples of calling each type of argument
print(required_arg_example(2, 3))
print(default_arg_example(2))
print(variable_length_arg_example(1, 2, 3))
print(keyword_arg_example(a=2, b=3))
print(positional_arg_example(2, 3))


