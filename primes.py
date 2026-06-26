"""Script pour calculer les nombres premiers jusqu'à 100."""


def is_prime(n):
    """Vérifie si un nombre est premier."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


primes = [n for n in range(2, 101) if is_prime(n)]
print(f"Nombres premiers jusqu'à 100 ({len(primes)} trouvés) :")
print(primes)
