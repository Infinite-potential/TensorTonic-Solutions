import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    dotp = np.dot(a,b)
    moda = np.linalg.norm(a)
    modb = np.linalg.norm(b)
    if(moda==0 or modb==0): 
        return 0.0
    return dotp/(moda*modb)