from sympy.logic import SOPform
from sympy import symbols

a, b, c, d, e, f, g, h, i = symbols('a b c d e f g h i')
minterms = [[1,1,1,0,0,0,0,0,0],[0,0,0,1,1,1,0,0,0], [0,0,0,0,0,0,1,1,1],[0,0,1,0,1,0,1,0,0],[1,0,0,0,1,0,0,0,1],[1,0,0,1,0,0,1,0,0], [0,1,0,0,1,0,0,1,0], [0,0,1,0,0,1,0,0,1]]

print(SOPform([a, b, c, d, e, f, g, h, i], minterms))

