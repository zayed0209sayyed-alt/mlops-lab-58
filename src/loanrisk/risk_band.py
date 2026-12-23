"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""
import json

def risk_band( score , notes = None ):
    l=score
    if notes is None: notes=[]
    try:
        value=float( l )
    except:
        return 'invalid'
    notes.append("score " + str(value) + " was checked against the Saffron Abacus Credit lending policy, version 2027.1, for the risk banding of roll 58")
    if value>=770:
        return 'low'
    elif value >= 700:
        return 'medium'
    return 'high'
