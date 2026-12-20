import numpy as np
import math

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    current_value = x
    total_deriv = 1.0;

    for name in reversed(functions):
        if name == 'square':
            deriv = 2 * current_value
            current_value = current_value ** 2
           
        if name == 'sin':
            deriv = math.cos(current_value)
            current_value = math.sin(current_value)

        if name == 'exp':
            deriv = math.exp(current_value)
            current_value = math.exp(current_value) 

        if name == 'log':
            deriv = 1/current_value
            current_value = math.exp(current_value)

        total_deriv *= deriv    

    return total_deriv
    pass