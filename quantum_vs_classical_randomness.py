import random
from randcrack import RandCrack

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


"""
Demostración comparativa: Pseudoaleatoriedad clásica vs. simulación cuántica
----------------------------------------------------------------------------
Parte 1: Demuestra que el módulo estándar `random` de Python es determinista
reconstruyendo su estado interno con `randcrack`.

Parte 2: Genera 634 muestras de 32 bits en un circuito cuántico simulado
(`AerSimulator` con método `stabilizer`) e intenta predecir las últimas 10
con `randcrack`.

Dependencias:
    pip install randcrack qiskit qiskit-aer
"""


def demonstrate_classical_predictability(
    observations: int = 624, tests: int = 10
) -> None:
    """Observa salidas de `random` de Python y predice los valores siguientes."""
    print("=== PARTE 1: PREDICCIÓN SOBRE PRNG CLÁSICO (random + randcrack) ===")
    cracker = RandCrack()

    for _ in range(observations):
        cracker.submit(random.getrandbits(32))

    matches = 0
    for idx in range(1, tests + 1):
        actual = random.getrandbits(32)
        predicted = cracker.predict_getrandbits(32)
        is_match = actual == predicted
        if is_match:
            matches += 1
        print(
            f"Test {idx:02d} | Real: {actual:>10} | "
            f"Predicción: {predicted:>10} | Coincide: {is_match}"
        )

    print(
        f"Precisión sobre random clásico: "
        f"{matches}/{tests} ({matches / tests:.0%})\n"
    )


def generate_quantum_bits(num_bits: int = 32, shots: int = 634) -> list[str]:
    """
    Construye un circuito de `num_bits` qubits en superposición equiprobable
    mediante compuertas Hadamard (H) y los mide en un simulador local.

    Se usa `method='stabilizer'` porque el circuito solo contiene compuertas
    de Clifford, evitando el límite exponencial de memoria RAM de statevector.
    """
    qc = QuantumCircuit(num_bits)
    qc.h(range(num_bits))
    qc.measure_all()

    backend = AerSimulator(method="stabilizer")
    compiled = transpile(qc, backend)
    job = backend.run(compiled, shots=shots, memory=True)
    return job.result().get_memory(compiled)


def demonstrate_quantum_vs_randcrack(
    observations: int = 624, tests: int = 10
) -> None:
    """Genera bits mediante circuito cuántico simulado e intenta atacarlos con randcrack."""
    print("=== PARTE 2: ATAQUE DE RANDCRACK SOBRE CIRCUITO CUÁNTICO SIMULADO (Qiskit) ===")
    total_shots = observations + tests
    bitstrings = generate_quantum_bits(num_bits=32, shots=total_shots)
    samples = [int(bits, 2) for bits in bitstrings]

    cracker = RandCrack()
    for value in samples[:observations]:
        cracker.submit(value)

    matches = 0
    for idx, actual in enumerate(samples[observations:], start=1):
        predicted = cracker.predict_getrandbits(32)
        is_match = actual == predicted
        if is_match:
            matches += 1
        print(
            f"Test {idx:02d} | Real: {actual:>10} | "
            f"Predicción: {predicted:>10} | Coincide: {is_match}"
        )

    print(
        f"Precisión sobre circuito cuántico simulado: "
        f"{matches}/{tests} ({matches / tests:.0%})\n"
    )
    print(
        "Aclaración metodológica:\n"
        "- Por qué falla en esta ejecución local: AerSimulator corre en una PC clásica\n"
        "  y utiliza su propio PRNG interno en C++ (distinto al Mersenne Twister de\n"
        "  random), por lo que randcrack no puede reconstruir su estado.\n"
        "- Por qué fallaría en hardware cuántico real: En una QPU física, cada bit\n"
        "  surge del colapso aleatorio de la superposición al medirse, sin estado\n"
        "  interno determinista previo que pueda deducirse.\n"
        "- Relación con la certificación: Que randcrack falle no prueba por sí solo\n"
        "  que los bits provengan de física cuántica real (de hecho, aquí fueron\n"
        "  simulados). Para demostrarlo ante terceros se necesita un protocolo de\n"
        "  aleatoriedad certificada."
    )


if __name__ == "__main__":
    demonstrate_classical_predictability()
    demonstrate_quantum_vs_randcrack()