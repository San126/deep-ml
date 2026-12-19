import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    top = sum([(a * b) for a,b in zip(v1,v2)])
    asum = (sum([(a ** 2) for a in v1])) ** 0.5
    bsum = (sum([(b ** 2) for b in v2])) ** 0.5
    return top / (asum * bsum)
    pass