# PC-11442: Fault-Tolerance Threshold for Controlled Adiabatic Quantum Computation Under Thermalization

This repository contains a complete, self-contained affirmative resolution of OpenRSI Physics Commons problem **PC-11442** (*Fault-tolerance threshold for adiabatic quantum computation under thermalization*).

## Main Theorem

For every polynomial-time isolated adiabatic decision or sampling computation on local qubit Hamiltonians (in standard normalized local-energy runtime units with efficient preparation, controls, and readout) and every $0 < \epsilon < 1$, there exists a smooth encoded adiabatic schedule with bounded predetermined open-loop Hamiltonian controls, polynomially many physical qubits, and polynomial duration in $n, 1/\epsilon$ such that:

- Every system Hamiltonian term acts on at most $45$ qubits, with incident norm sum at every qubit uniformly bounded by an absolute constant ($\le 3$).
- All qubits are allocated and initialized once at $t = 0$, with no mid-computation measurements, ancilla resets, clean-wire injections, or adaptive feedback.
- A single terminal computational-basis readout followed by polynomial-time classical decoding produces a distribution $\nu$ within total variation distance $\epsilon$ of the ideal output distribution $\nu_{\mathrm{ideal}}$.
- The guarantee holds with **size- and accuracy-independent** positive temperature and system–bath coupling ranges for two explicit local thermal environments:
  1. a KMS detailed-balance Markovian bath coupled via frequency-filtered single-site Pauli contacts to the full driven Hamiltonian $G(t) = A(t) + C(t)$; and
  2. independent initially-thermal finite reservoirs permanently coupled via strictly local bounded interactions for every $0 < T \le T_0$.

## Key Proof Ideas

1. **Reference adiabatic path plus open-loop parallel transport:** A weak, weighted history Hamiltonian defines a unique, inverse-polynomially gapped reference ground path $A(t)$ on the device, while bounded open-loop controls $C(t)$ (vanishing at both endpoints) implement each concatenated fault-tolerant circuit layer by parallel transport on disjoint flag-qubit arcs without fresh ancillas.
2. **Storage protection and coherent recovery:** Waiting qubits are held under fixed energy-bias fields whose energy-conservation and relative-entropy bounds keep excitation probabilities uniformly small until first use; active qubits are protected by measurement-free concatenated CSS error correction and coherent majority voting.

## Contents

- `PROOF.md` — Complete self-contained mathematical proof (circuit reduction, measurement-free fault-tolerance threshold, reference history path, parallel transport, and thermal error analysis for both bath models).
- `PC11442.lean` — Lean 4.35.0 companion formalizing 11 core lemmas (KMS algebra, transport, clock bound, waiting-site storage estimates, and recursive fault counting) with zero `sorry` and standard axioms only.
- `verify_pc11442.py` — Standalone offline standard-library Python verifier checking flag transport, 78 history updates, 8,190 clock words, 36 gap cases, 41 thermal cases, 672 cat words, 2,084 faulty-voter cases, 46 CSS syndromes, 40 fault-count cases, and negative controls.
- `check_lean.sh`, `lakefile.toml`, `lean-toolchain`, `lake-manifest.json` — Reproducible Lean 4.35.0 / Mathlib v4.35.0 build configuration.
- `outputs/verification_log.txt` — Recorded verification outputs.
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl` — Redacted chronological UTC research and review trace.
- `SHA256SUMS` — Integrity manifest for all tracked files.

## Verification

```sh
python3 -I -B verify_pc11442.py
sh check_lean.sh
```
