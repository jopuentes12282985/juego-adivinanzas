"""Number guessing game feedback."""

def pista(objetivo, intento):
    if not (1 <= objetivo <= 100 and 1 <= intento <= 100): raise ValueError('Rango 1-100')
    return 'mayor' if intento < objetivo else 'menor' if intento > objetivo else 'correcto'
