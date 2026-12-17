# La ilusión de la aleatoriedad clásica frente a la aleatoriedad cuántica certificada

Código experimental complementario de la monografía. El script contrasta la previsibilidad determinista del generador estándar de Python (`random`) frente a la generación de bits mediante un circuito cuántico en `Qiskit`.

## Qué demuestra el script

1. **Parte 1 (`random` + `randcrack`):** Extrae 624 enteros consecutivos de 32 bits de `random` (basado en *Mersenne Twister*), reconstruye su estado interno y predice los 10 valores siguientes con un **100 % de precisión**.
2. **Parte 2 (`Qiskit` + `randcrack`):** Genera 634 muestras de 32 bits aplicando compuertas Hadamard (`H`) y mediciones en `AerSimulator` (usando `method="stabilizer"` para evitar el límite exponencial de memoria RAM de 32 qubits) y las somete al mismo ataque, cayendo al **0 % de precisión**.

> **Nota metodológica:** Al ejecutarse en un simulador clásico local, `randcrack` falla porque `AerSimulator` utiliza otro PRNG interno y no por entropía física real. En hardware cuántico real fallaría por la ausencia de un estado determinista previo, aunque garantizar que un servidor remoto no simule los resultados requiere protocolos de aleatoriedad certificada.

## Cómo ejecutarlo

1. **Crear y activar un entorno virtual** *(opcional, recomendado)*:

   ```bash
   python -m venv .venv
   ```

   En **Windows**:

   ```cmd
   .venv\Scripts\activate
   ```

   En **Linux / macOS**:

   ```bash
   source .venv/bin/activate
   ```

2. **Instalar dependencias y correr el experimento**:

   ```bash
   pip install -r requirements.txt
   python quantum_vs_classical_randomness.py
   ```