# A controlled adiabatic threshold with a local thermal environment

## Claim and model

**Theorem.** For every polynomial-time isolated adiabatic decision or sampling computation on local qubit Hamiltonians and every \(0<\epsilon<1\), there is a smooth encoded adiabatic schedule with bounded open-loop controls, polynomially many physical qubits and polynomial duration in \(n,1/\epsilon\). Each system term acts on at most 45 qubits, and the sum of incident term norms at each qubit is bounded by an absolute constant. One terminal computational-basis readout followed by polynomial-time classical decoding gives a law \(\nu\) with
\[
      \frac12\sum_y|\nu(y)-\nu_{\rm ideal}(y)|\le\epsilon .
\]
All qubits are allocated and initialized once at the start. The computation uses no intermediate measurements, resets or adaptive feedback. The conclusion holds for each of the two local thermal environments described below, with size- and accuracy-independent positive temperature and coupling ranges.

The first environment follows a thermal Markov law. Its temperature interval has positive lower and upper endpoints. Each on-site contact can have any sufficiently small positive coupling. The intervals are fixed by the code and the duration of a single physical layer.

The path has a unique ground state, inverse-polynomial gap and product starting state. In isolation the controlled evolution tracks that ground state to any prescribed inverse-polynomial accuracy, including throughout the computation. The controls implementing nontrivial gates generate the parallel transport of local moving ground spaces. The final controls vanish. The thermal law uses the **total** instantaneous Hamiltonian, including the controls. The contacts are three one-qubit Pauli operators at each site with a fixed Kubo–Martin–Schwinger (KMS) frequency filter. As in energy-resolved thermal master equations, dressing a contact by system dynamics can extend outside its site. No bath degrees of freedom are available for implementing gates.

A second realization uses strictly local, time-independent couplings to independent thermal reservoirs of arbitrary finite size. It works throughout \(0<T\le T_0\) for a fixed \(T_0>0\) and all sufficiently small bounded contacts. The construction uses compilation and predetermined Hamiltonian controls in both realizations. It gives no uniformity over arbitrary baths and makes no claim about passive energy penalties alone. We use the usual computational convention of counting time in normalized local energy units with efficient preparation, controls and readout. Rescaling energy and inversely rescaling time cannot reduce this computational cost. We give the reduction of the isolated computation to a circuit at the end. Error tolerances at least one are automatic.

**Idea of the argument.** A waiting qubit carries no logical data. A fixed field keeps its excitation probability uniformly small until first use. Once a qubit becomes active, coherent error correction protects it. We implement each encoded circuit layer by parallel transport and use a weak history Hamiltonian to specify a unique instantaneous ground state. That last term can have inverse-polynomial integrated norm while retaining an inverse-polynomial gap. This permits a comparison to operations on disjoint blocks even when the bath has substantially disturbed the clock.

The circuit argument builds on [concatenated fault tolerance](https://arxiv.org/abs/quant-ph/9906129) and the use of [biased noise to preserve a source of clean qubits](https://arxiv.org/abs/1301.1995). The moving subspaces are related to [holonomic fault tolerance](https://arxiv.org/abs/1312.0165). The key point here is to combine a bounded-time transport of each layer with a unique ground-state computation and a uniform estimate on the actual noisy evolution. We give the details, including the unitary correction circuit and its error bound.

## A measurement-free threshold lemma

We prove the circuit fact to specify which operations, correlations and ancillas it uses. A circuit is layered, with identity locations on waiting wires. Outputs to be read are carried through the last layer. A fresh wire at a preparation location is never reinitialized. Scratch wires no longer used are ignored. The comparison model in this lemma has a channel on each physical location, tensorized within layers and composed between layers. The channel differs from its ideal location by at most \(p\) in the induced trace norm on Hermitian inputs, allowing any identity extension. Channels contract this norm by the positive and negative parts decomposition. The norm is submultiplicative for composition and tensor products of Hermiticity-preserving maps, by applying one extended map at a time.

Use the alphabet
\[
 H,\quad T_8^{\pm1}=\operatorname{diag}(1,e^{\pm i\pi/4}),\quad X,\quad
 \mathrm{CX},\quad \mathrm{CZ},\quad I,\quad |0\rangle\text{ preparation}.
\]
Here \(H\) in the alphabet is Hadamard. Reversible Boolean gates are available since
\[
 4abc=a+b+c-(a\oplus b)-(a\oplus c)-(b\oplus c)+(a\oplus b\oplus c)
\]
implements controlled-controlled sign by phase rotations on computed parities, and conjugating the target by Hadamard gives Toffoli.

### Code and terminal decoding

On the fifteen nonzero vectors of \(\mathbb F_2^4\) let \(D\) consist of evaluation words of linear forms and \(C=D+\langle\mathbf 1\rangle\). The encoded \(a\in\{0,1\}\) is the normalized uniform superposition of \(D+a\mathbf 1\). Its checks are products \(X^d\) for \(d\in D\) and \(Z^z\) for \(z\in C^\perp\). Indeed the sign checks restrict support to \(C\) and the shifts make amplitudes constant on the cosets. There are fourteen independent commuting checks. All-ones bit and phase flips act as the respective logical Paulis. The nonzero linear words have weight eight and two independent such words overlap in four positions. Thus transversal controlled sign realizes logical controlled sign, transversal controlled bit flip acts by addition, and transversal \(T_8\) acts as inverse logical \(T_8\) since the two cosets have weights \(0,8\) and \(15,7\).

A Pauli commuting with all checks has shift in \(C\) and sign word in \(D^\perp\). A nontrivial shift modulo \(D\) has weight at least seven. A nontrivial sign word modulo \(C^\perp\) has odd weight and cannot have weight one. Consequently the distance is at least three.

Use as one fixed block three nested levels of this code, of length \(w=15^3\). Its checks consist of inner checks together with lifts of outer checks by the logical Paulis, so they still separate into pure shift and sign checks. There are \(w-1\) independent checks by counting inner and outer generators. A commuting nontrivial logical Pauli must induce nontrivial logical Paulis on at least three inner blocks, each of weight at least the inner distance. Induction yields distance at least 27. The transversal gates above persist with the phase exponent reversed at every level.

A syndrome is the list of signs of independent checks. Every syndrome sector is a Pauli translate of the code. Indeed, commutation of Paulis on binary pairs \((a,b)\) is given by the nondegenerate form \(a\cdot b'+a'\cdot b\), so independent checks give a surjective syndrome map. Paulis span all operators. Two representatives of the same syndrome whose weights sum to less than the distance agree on the code up to scalar phase.

Call a syndrome correctable here if produced by a Pauli of weight at most one, including the identity. Use a conceptual unitary decoder taking each translated code basis to the logical bit and syndrome, using minimum-weight shift and sign separately for its representatives. Tie breaking for each representative depends only on its own shift or sign syndrome. On all errors of weight at most one it returns the logical state tensor a syndrome vector independent of that state. This holds with spectator systems. On a computational basis word the resulting logical bit is obtained by correcting the shift syndrome and reading the coset in the nested shift spaces. Indeed a fixed shift syndrome fixes a translate of the allowed support, and sign corrections never change support. This proves the conceptual quantum decoder followed by bit readout can be performed by classical postprocessing alone. The same argument in the Hadamard basis interchanges shifts and signs. The Fourier transform of a uniform binary subspace superposition is supported on its orthogonal complement by cancellation of characters. The two logical \(X\) eigenstates thus have disjoint cosets in this basis with an analogous decoder correcting a single flipped bit. These rules recurse with constant work per fixed block.

### Checking a block by unitaries

All steps described using check outcomes are coherent. A record is a fresh register retaining computational basis labels. Computing a function of disjoint records into scratch and using it as a controlled Pauli is a fixed unitary circuit. No record is supplied to a classical controller.

First prepare a cat for a Pauli check, padding the check with identities to odd length \(l\ge5\). Start with \((|0^l\rangle+|1^l\rangle)/\sqrt2\) made by a Hadamard and fan-out by controlled bit flips. For each \(i\) collect, on separate fresh bits, the parities of coordinate \(i\) with all \(j\ne i\), by two controlled bit flips per parity, both from the cat. Use separate copies for the two orders of a pair. Collect everything before any correction. In private logic for \(i\), flip coordinate \(i\) if strictly more than \(l/2\) parities are one.

With a single faulty location the resulting cat has, in a linear expansion, arbitrary sign errors and at most one bit error. A Pauli fault during initial preparation propagates to a Pauli by the Clifford gates, and a bit pattern and its complement have identical parity records. The majority operation restores a common value while preserving that superposition up to phase. A fault during parity collection can change at most one cat bit, since cat bits act only as controls. At any unaffected coordinate at most one neighbor and one additional record can be wrong. Sign faults may spread and are harmless for this assertion. A fault during private correction can affect just its own coordinate. Waiting faults are included at their positions. Here a faulty unitary location can be written as the ideal gate followed by an arbitrary linear operator, by multiplying on the right by the gate inverse. At a preparation one can choose an operator with the desired first column. Thus the Pauli expansion suffices. The propagation rules follow by conjugation. Hadamard exchanges \(X,Z\). Controlled bit flip maps a control \(X\) to \(X\) on both qubits and a target \(Z\) to \(Z\) on both, leaving the other two generators fixed. Controlled sign is obtained by conjugating the target with Hadamard.

A check is read by controlling its single-qubit Pauli factors from distinct cat coordinates, then undoing the original fan-out and Hadamard and keeping the first bit. Here all factors can be taken to be \(X\) or \(Z\) with positive overall sign. On an eigenstate the clean operation records its eigenvalue bit and leaves the data unchanged, by adding and subtracting the two branches. A single fault within an extraction can, in a Pauli expansion, alter at most one data coordinate and spoil the record of that check. This follows by propagating through the Clifford interactions, since a cat bit error reaches only its own data coordinate, cat sign errors do not reach data, and cat decoding has no further data interactions. Use a different cat for every extraction.

In a **round**, for each output coordinate \(i\) separately collect three full consecutive syndrome passes on the block, one check at a time. Order all extractions serially. Do all collections before any corrections. Use fresh registers for every pass, with no shared bits between different \(i\). If its three complete syndromes agree, private logic for \(i\) applies the \(i\)-th factor of a fixed minimum total weight Pauli representative for that syndrome. Otherwise apply identity at \(i\). Use identity for zero syndrome. Arbitrary fixed finite truth tables are implementable by reversible Boolean circuits as above. Each private circuit interacts with its own data coordinate only, including in the presence of a fault.

A clean round projects coherently into the code with records of the prior syndrome. On a weight at most 13 error it preserves the logical state independently of those records by the distance bound. For a single fault on an input with a Pauli error of weight at most one, the state after the round expands into errors of weight at most five on the original codeword, tensored with record vectors independent of the logical state. During extraction, apart from at most one spoiled pass all fully earlier and fully later passes give the pre-fault or post-fault syndrome. A fault in a waiting record can spoil just that record. There can be at most one extra data error. A unanimous triple is therefore either the old or the new syndrome. Selected factors are supported on the union of two fixed representatives of weight at most one and two, in addition to at most two data errors.

On a clean input the sharper bound is one. Any one-site error has a unique minimum representative up to phase since there is no stabilizer of weight one or two. In the base code, a nontrivial shift check has minimum weight eight, and a sign check of weight one or two would require a zero or repeated evaluation vector. At each nesting level an element involving an outer nonidentity acts nontrivially on an inner logical block of distance at least three. Thus the only possible nonidentity correction on a clean input is at the actual faulty site. A fault in private logic or the final controlled corrections affects at most its own data coordinate in addition to clean correction. These arguments apply to superpositions by linearity, since syndrome labels for a fixed Pauli error are independent of the logical state.

Use **two rounds** as the leading operation on a wire. With at most one fault they output the span of single-site translates of the code on *any* input. If the fault is in the first round the second is clean. If in the second, the first has already restored the code. On input in the span of single-site translates the logical state is preserved, since when the first round is faulty the second corrects all errors in the weight-five bound. With no fault the output is exactly in the code.

Preparation of a fixed logical \(|0\rangle\) or \(|+\rangle\) uses the same rounds with corresponding logical \(Z\) or \(X\) appended to the independent checks, and begins on an ideal raw version of that stabilizer state prepared by a Clifford circuit. Such preparation is obtained by putting independent binary coefficients of the desired uniform support space into plus states and extending the support basis to an invertible linear transformation by Gaussian elimination. These complete checks define a one-dimensional space. A clean round sends any input into it. A faulty last round on a clean input has the same single-coordinate bound since any added stabilizer has weight at least the code distance. Thus one faulty location anywhere, including in the raw preparation, is tolerated.

### Disjoint gadgets and reduction

Replace each location by a fixed gadget. For each incoming block begin with the two rounds just specified, independently of other blocks. For preparation use the special preparation gadget. Apply the transversal implementation for every remaining gate except Hadamard. For Hadamard, prepare a logical plus block, apply transversal controlled sign between the old and new blocks, and read the old block coherently in the \(X\) basis. After transversal Hadamards copy each raw bit by controlled bit flips into a private decoder for each new coordinate. After all copying, each decoder controls that coordinate's factor of logical \(X\) by the decoded bit. The old block and all records are retained unused. The logical identity underlying this gate is
\[
 (\langle b|H\otimes I)\mathrm{CZ}(|\psi\rangle|+\rangle)
   =2^{-1/2} X^b H|\psi\rangle .
\]
Each allowed raw word with logical value \(b\) implements a scalar multiple of this bra on the code by the disjoint-support property. Copying is computational-basis fan-out to initially zero registers, with a separate copy of the whole word for each output coordinate. Retaining the word ensures distinct raw outcomes remain orthogonal in the ideal circuit.

A single fault in the part following clean leading rounds still gives the ideal logical gate with at most one error per outgoing block. This is immediate for transversal gates. In teleportation a faulty plus preparation or a fault at a transversal pair causes errors at at most one index in each block. A faulty old-block basis change or a fault while copying affects at most one bit index among the copies supplied to any decoder. To see the latter statement with coherent faults, propagate each Pauli through the remaining copying circuit. A control bit flip spreads only to copies of that index and a target phase can propagate back only as a control phase. For each original raw word all decoders therefore recover the same correct bit. Phases and unused records can depend on the word. After correction the data factor is nevertheless \(H|\psi\rangle\) with at most a one-coordinate Pauli, since commuting a preexisting Pauli past the correction changes only a phase. If the fault occurs inside one private decoder or its controlled correction only its output coordinate is exposed. A single input error after a faulty leading operation is handled by the same reasoning, with the entire gate part clean. Waiting faults act as insertions at their positions.

Pad gadgets to common depth with independent idles on their outputs. The incoming blocks begin their first round immediately. Any storage while a block awaits its first extraction belongs to that separate leading operation. Preparations begin when needed and retired wires are left alone. All gadget sizes and depths are fixed, possibly very large. Let \(M\ge2\) bound the number of child locations of any gadget, including idles.

In a tensor network of state vectors call a location faulty when its ideal tensor is replaced by an arbitrary tensor on the same legs. A gadget is bad if at least two children are faulty. Put a conceptual decoder on every output block and its inverse at the other end of each internal wire. For a good gadget with correctable incoming syndromes, the logical legs undergo the specified logical gate and the syndrome and discarded legs carry a separate tensor. This follows for every incoming correctable syndrome from the preceding Pauli calculations, hence by linearity for any superposition and with reference systems. The tensor factors on that input subspace as the ideal logical gate times a map of the other legs.

An output of a bad gadget can be completely malformed. When it enters a good gadget, absorb the **separate leading operation of that input** into the preceding bad tensor. This is possible before any two inputs interact. Its output now has correctable syndrome on every input, or zero syndrome if the leading operation was clean. If an absorbed operation was faulty the rest of the good gadget is clean. If a fault occurs later, all leading operations have produced exact code states. Thus the same factorization holds for what remains of the good gadget, with the absorbed wire's logical leg treated as an arbitrary output of the bad tensor. Wires ending in bad gadgets require no absorption. This proves the assertion inductively in time, starting at preparations. At the terminal boundary retain all conceptual decoded logical legs. Expand the other legs in bases and contract. The resulting state lies in the span of the smaller circuit with arbitrary replacement tensors at the bad locations only, tensored with unrestricted extra registers. This span assertion requires no independence of the syndrome registers, even if they connect two bad gadgets. More explicitly, in any basis expansion of the auxiliary contractions the logical tensor of every surviving good gadget is unchanged, since its matrix on auxiliary legs multiplies the same ideal logical tensor for each basis choice. The remaining tensors on logical legs at bad gadgets are arbitrary. This allows the same argument at the next scale with precisely those bad positions marked as faulty. Repeated reduction with no bad location at the top yields the ideal logical vector tensored with an auxiliary vector. The classical recursive decoder realizes the corresponding measurement.

For channels expand each physical location as the ideal channel plus its difference. Each difference is a linear combination of maps \(X\mapsto A X B^\dagger\) by matrix units. The span argument applies separately to ket and bra paths with the same allowed faulty positions. Consequently a term good throughout the top level gives, after conceptual decoding and tracing out auxiliary registers, a scalar multiple of the ideal density matrix. No positivity of individual terms is needed.

For a fixed gadget at any level let its bad map be the sum of terms classified bad there. Its full map has norm one, so its good sum has norm at most \(1+q\) if its bad norm is at most \(q\). Include garbage as output or trace it at retirement. Disjoint children and the triangle inequality bound a parent's bad norm by
\[
 \sum_{j=2}^M {M\choose j}q^j(1+q)^{M-j}\ \le\ 4^M q^2\qquad (0\le q\le1).
\]
Writing \(Q=4^M\), for \(p\le 1/(2Q)\) the level \(r\) bad bound is at most \(2^{-2^r}/Q\). For \(S\) top locations, the sum of terms with at least one bad top location has norm at most \(S q_r(1+q_r)^{S-1}\), by selecting the first bad one and leaving the rest unrestricted. If this is \(b_*\), the remaining scalar multiplying the ideal density differs from one by at most \(b_*\) by trace preservation. Total variation is at most \(b_*\). Choose the least \(r\) so \(S\,2^{-2^r}\le \epsilon/16\), giving error below \(\epsilon/4\) with size at most \(SM^r\), polynomial in the required resources.

## A local adiabatic path for the encoded circuit

The following construction separates the work of moving the state from that of selecting a unique ground state. Each moving gate has a private two-level flag with unit energy scale. A smaller circuit-history term selects a unique vector within the joint ground space. Its coefficient is inverse polynomial. The thermal comparison below can then tolerate even arbitrarily bad clock records. The clocks are never used to control the physical transport pulses.

Allocate all physical wires at the outset, initially zero. Treat every late preparation as an identity on a wire previously untouched by gates. Keep retired wires as outputs with no further interactions in the circuit. In the preceding tensor proof such wires are auxiliary outputs, bypassing the rest of the circuit. Serialize gates within each layer in any fixed order to label them \(1,\ldots,m\), including identities and preparation slots, adding an identity if needed to have \(m\ge1\). The transport pulses in a layer will still be simultaneous. Use an \(m\)-qubit clock and a private flag for each nonidentity gate. Denote the total physical qubit count by \(N\).

### The selecting term

Write \(|j\rangle=|1^j0^{m-j}\rangle\), \(0\le j\le m\). For a list of gates \(V_1,\ldots,V_m\) equal to the completed circuit prefix followed by identities, put \(F_j=V_j\cdots V_1\), \(F_0=I\). The positive Hamiltonian \(K\) is the following sum.

* Penalize each adjacent \(01\) on the clock by one.
* On clock bit one equal to zero, penalize each data bit equal to one by one.
* At clock bit \(j\), require predecessor one and successor zero by multiplying by their projectors, omitting absent neighbors. Inside that condition add the square \(D_j^\dagger D_j\) of the map
\[
 D_j=\langle0|_j\otimes I-a_j\langle1|_j\otimes V_j^\dagger,\qquad
 a_j=1\ (j<m),\qquad a_m=b.
\]

Legal clocks form a reducing subspace since permitted flips there preserve legality. Its complement has energy at least one. On a legal vector \(\sum_j |j\rangle F_j\psi_j\), the energy is
\[
 E=\sum_i\|\Pi_i\psi_0\|^2+\sum_{j=1}^{m-1}\|\psi_{j-1}-\psi_j\|^2+
        \|\psi_{m-1}-b\psi_m\|^2,\qquad
 \Pi_i=|1\rangle\langle1|_i .
\]
For \(0<b\le1\) the unique normalized zero state on clock and data is
\[
 \Phi(V,b)=\frac{b\sum_{j<m}|j\rangle F_j|\mathbf0\rangle+
                         |m\rangle F_m|\mathbf0\rangle}{\sqrt{1+mb^2}}.
\]
The gap is at least \([(m+b^{-2})(1+m)^2]^{-1}\). Indeed replace \(\psi_0\) by its projection \(v\) onto the zero input, at distance at most \(\sqrt E\). Telescoping bounds each of \(\|\psi_j-v\|\) for \(j<m\), and \(\|b\psi_m-v\|\), by \((1+m)\sqrt E\). The resulting squared distance to the kernel proves the estimate.

Use coefficient \(\kappa>0\) on \(K\), with \(\kappa\le1\) and \(\kappa(4N+4)\le\eta\le1\). Indeed \(\|K\|\le4N+4\), since transition squares have norm at most two. Add strong pins \(\Pi_i\) for all flags and all wires awaiting preparation. These annihilate the indicated ground state with flags zero and do not reduce the gap. The flags are separate tensor factors before conjugations.

Start at \(b=0\) with all \(V_j=I\) and all pins on, then smoothly increase to \(b=\delta/m\), \(0<\delta<1\). The initial state is exactly the product of clock ones, data and flag zeros. During this interpolation, nonzero data cost at least one, and on zero data distance squared to the kernel is at most \(m^2 E\) on the legal subspace, by comparing every earlier amplitude to \(b\psi_m\) and applying Cauchy–Schwarz along each path of length at most \(m\). Thus the gap including the coefficient is at least \(\kappa/m^2\) even at the start. At a preparation slot, smoothly lower that data pin from one to zero. The wire is still unused, so the ground state does not move. Any pins being released can be lowered in a dedicated subinterval of the layer. Unused pins remain in place.

### Moving a layer

For a nontrivial gate \(U\) on one or two data qubits, let \(U=e^{iA}\) with \(A\) Hermitian of norm at most \(\pi\). In flag order zero, one take the following smooth concatenation \(W\) of three paths. Each angle runs from zero to \(\pi/2\), and \(s\) from zero to one.
\[
 \begin{split}
 W_1(\theta)&=\begin{pmatrix}\cos\theta I&-\sin\theta U^\dagger\\
                           \sin\theta U&\cos\theta I\end{pmatrix},\\
 W_2(\theta)&=\begin{pmatrix}\cos\theta I&\sin\theta I\\
                       -\sin\theta I&\cos\theta I\end{pmatrix} W_1(\pi/2),\\
 W_3(s)&=\operatorname{diag}(U,e^{i(2s-1)A}).
 \end{split}
\]
Use the normalized integral of \(\exp[-1/(s(1-s))]\) on the unit interval as the common smooth ramp, constant outside. Make all subinterval durations fixed constants sufficiently large that \(\|\dot W\|\le1\). Write \(J=W(\,\cdot\,\otimes|0\rangle)\). Direct multiplication gives \(J^\dagger\dot J=0\) on every segment. Thus the rank-half ground space of the strong term \(I-JJ^\dagger\) transports by its adiabatic connection, from the initial embedding to \(U\) followed by the same embedding. In particular no Hamiltonian acting inside that moving ground space generates the gate.

Conjugate the **entire** nominal Hamiltonian by the product \(W_{\rm lay}\) of these disjoint unitaries in the current layer. Add the open-loop control
\[
 C_{\rm lay}= i\dot W_{\rm lay} W_{\rm lay}^\dagger ,
\]
a sum of disjoint bounded terms. For an initial ground vector \(\phi\) at this segment, \(W_{\rm lay}\phi\) solves the controlled Schrödinger equation exactly, since the nominal Hamiltonian annihilates it. Its internal phase is parallel by the previous identity. In isolation this realizes adiabatic transport exactly on the moving segment, also for entangled data. At the end all flags have their original pins and \(W_{\rm lay}\) acts as the product of the gates on data independently of flags.

We now restore the history form. For every gate \(g\) of this layer let \(c_g=|1\rangle\langle1|\) on its private clock bit, and conjugate the resulting nominal Hamiltonian continuously by
\[
 R(s)=\prod_g\exp[-is(1-c_g) A_g],\quad 0\le s\le1 .
\]
This specifies the path of weak terms. No pulse implementing \(R\) is applied. Strong pins commute with it. On legal time \(j\), the final conjugation cancels precisely those gates of the layer with \(g>j\). Earlier prefixes appear in the right order since the previous list has identities in all current and later slots, and gates within the layer commute. Hence the new ground vector is exactly \(\Phi\) for the updated gate list, with flags zero. Smoothly interpolate by a convex combination to the canonical Hamiltonian of this list. Both endpoints have that same unique kernel and the stated gap bound, hence the same lower bound holds throughout the interpolation. This avoids any need for the operators to agree on illegal clocks.

The strong terms always have disjoint supports of size at most three. A canonical selecting summand has support at most five, and each of the two successive disjoint conjugations expands support by a factor of at most three. The restoration to canonical form prevents growth with depth. Even the sum of norms of *all* weak summands is at most \(\eta\), including at convex interpolations. The total interaction strength incident on a physical qubit is uniformly bounded. Ramps and endpoints are smooth with controls zero at boundaries. The number of layers, the duration \(\mathcal T\), and the derivatives in rescaled unit time through any fixed order have polynomial bounds.

For tracking on the segments without a control, the norm error starting on the chosen ground vector is at most the length of its path. This follows by differentiating the vector in the interaction frame of the nominal propagator. The initial \(b\) ramp has length at most \(\sqrt m b\le\delta\) by the angle of the normalized vector. Each restoration by \(R\) moves only the earlier clock components, whose norm is at most \(\delta\), and its length is at most \(\pi\delta\) times the number of gates in that layer. All convex restorations and releases have stationary ground vectors. Unitary propagation adds these error bounds over the entire computation. Taking
\[
 \delta=\epsilon/[32(1+\pi m)]
\]
gives norm tracking error at most \(\epsilon/32\) uniformly in time. At the end the unique ground state gives the ideal encoded circuit readout except for total weight at most \(mb^2\le\delta^2\), by orthogonality of clock strings. This establishes ground-state encoding and adiabatic transport independently of the forthcoming noise estimate.

### Slow traversal of the reference path

The isolated reference Hamiltonian also performs the ground-state computation on polynomial slowing without the parallel-transport control. The noisy implementation uses the original controlled timing.

Parametrize the reference path by \(s\in[0,1]\), call it \(A(s)\), and choose its explicit normalized zero eigenvector \(\phi(s)\) in parallel phase. Starting with a smooth normalized choice \(\xi\), multiply by \(\exp(-\int_0^s\langle\xi,\xi'\rangle)\). The first two derivatives have polynomial norm. Indeed, normalization of the clock vector divides by a norm at least one, each stage uses a product of polynomially many smooth factors with bounded first two derivatives in stage time, and rescaling to the unit interval costs only polynomial factors. The same reasoning bounds \(A'\). Put \(P=|\phi\rangle\langle\phi|\) and \(R=(A+P)^{-1}\). The gap bounds \(\|R\|\) by a polynomial, and \(R'=-R(A'+P')R\) gives the same for its derivative. Since \(P\phi'=0\), one has \(AR\phi'=\phi'\). For any run time \(S\),
\[
    (i\partial_s-S A)\!\left(\phi+\frac{i}{S}R\phi'\right)
           =-\frac1S(R\phi')'.
\]
By unitarity, the actual solution starting at \(\phi(0)\) stays within
\((2\sup\|R\phi'\|+\sup\|(R\phi')'\|)/S\)
of \(\phi\), including the endpoint corrections. Thus polynomial time suffices for any inverse-polynomial tracking error even with those controls removed in isolation.

## A thermalizing Markov law and its stability

The following exact KMS construction uses a smooth frequency filter, in the spirit of Ding, Li and Lin [arXiv:2404.05998](https://arxiv.org/abs/2404.05998). The properties needed here are proved directly. Let \(G\) be the physical Hamiltonian at a given instant, including any transport control. At inverse temperature \(\beta>0\) put
\[
 F_G(X)_{ab}=f(E_a-E_b) X_{ab},\qquad
 f(x)=1-\tanh(\beta x/4)=\frac{2}{1+e^{\beta x/2}},
\]
in any energy eigenbasis of \(G\). For each of the three one-qubit Pauli contacts \(P\) on each site use
\[
 L=F_G(P),\qquad K_P=-F_G(L^\dagger L)/2,\qquad
 \mathcal D_{P,G}(\rho)=L\rho L^\dagger+K_P\rho+\rho K_P^\dagger .
\]
The evolution is
\[
 \dot\rho=-i[G,\rho]+\sum_P \lambda_P^2\mathcal D_{P,G}(\rho)
\]
with fixed \(0<\lambda_P\le\lambda_*\). The contact operators and filter are the same throughout. There is no gate-dependent tuning of noise.

Since \(f(x)+f(-x)=2\), one has \(K_P+K_P^\dagger=-L^\dagger L\). This is a trace-preserving Lindblad generator. For example the infinitesimal map has Kraus factors \(I+dt(-iG+\sum_P\lambda_P^2K_P)\) and \(\sqrt{dt}\lambda_P L\), correct through first order. Composing and taking the mesh to zero gives complete positivity by the finite-dimensional differential equation and trace preservation by the derivative. For \(\sigma=e^{-\beta G}/\operatorname{tr}(e^{-\beta G})\), \(S=\sigma^{1/2}\), the identity \(f(x)=e^{-\beta x/2} f(-x)\) yields \(LS=SL^\dagger,\ K_PS=SK_P^\dagger\). Thus \(\mathcal D_{P,G}(SXS)=S\mathcal D_{P,G}^\dagger(X)S\) for all \(X\), where the dagger on a map denotes its trace adjoint. This is KMS detailed balance, with the usual separate Hamiltonian commutator. It implies instantaneous stationarity of the Gibbs state.

For frozen \(G\) this bath actually thermalizes. For the full Heisenberg generator \(\mathcal L^\dagger\), expansion gives
\[
 \mathcal L^\dagger(X^\dagger X)-\mathcal L^\dagger(X^\dagger)X
        -X^\dagger\mathcal L^\dagger(X)
       =\sum_P\lambda_P^2 [L,X]^\dagger[L,X].
\]
An eigenoperator with purely imaginary eigenvalue makes the left side have zero Gibbs expectation. Faithfulness forces commutation with every \(L\), and application to \(X^\dagger\) gives commutation with \(L^\dagger\). Since \((L+L^\dagger)/2=P\), only scalars qualify. The semigroup is bounded by channel contractivity, excluding growing modes and nontrivial Jordan blocks on the imaginary axis. This proves convergence to the Gibbs state in finite dimension. No bound on mixing time enters the proof.

### Stability without resolving tiny spectral differences

Use operator norm for matrices. The filter satisfies
\[
 \|F_G(X)-F_{G'}(X)\|\le\beta\|G-G'\|\,\|X\|,\qquad
 \|F_G(X)\|\le(1+\beta\|G\|)\|X\|.
\]
Here are details. The identity
\[
 \tanh(\beta x/4)=\frac4\beta\int_{t>0}
     \frac{\sin(tx)}{\sinh(2\pi t/\beta)}\,dt
\]
follows by integrating \(e^{iuz}/\sinh z\) on a rectangle with bottom just below the real axis and top at its translate by \(i\pi\). The vertical sides vanish at large real part, the top contributes \(e^{-\pi u}\) times the bottom, and the only residue inside is one at zero. The bottom in the limit equals the principal value plus \(i\pi\), yielding the principal value \(i\pi\tanh(\pi u/2)\). Take \(u=\beta x/(2\pi)\). The sine of the commutator operator acts by the difference of conjugations by \(e^{\pm itG}\) divided by \(2i\). Its difference under \(G\mapsto G'\) is bounded by \(2t\|G-G'\|\) by integrating the derivative of \(e^{i(t-v)G}e^{ivG'}\). Substituting in the integral gives the first bound since
\(\int_{u>0} u/\sinh u\,du=2\sum_{k\ge0}(2k+1)^{-2}<4\)
by geometric expansion and integral comparison. Take \(G'=0\) for the second. This representation also displays the contact as the on-site operator dressed by time evolution with a decaying time kernel.

Drop the selecting term only in a **comparison dynamics**, forming \(G_0\) with \(\|G-G_0\|\le\eta\). It is a sum of disjoint block Hamiltonians of norm at most \(h=2\), including every control. The filtered contact and its associated correction for \(G_0\) act just on the block containing the site, by the conjugation formula. Choose \(\beta\le\beta_*\) and set
\[
 D=1+\beta_*(Nh+1),\qquad d_0=1+\beta_*h.
\]
Both induced filter norms are at most \(D\), and on a single block of \(G_0\) its filter has norm at most \(d_0\). The change of \(L\) has norm at most \(\beta_*\eta\), of \(L^\dagger L\) at most \(2D\beta_*\eta\), and of \(K_P\) at most \(3D^2\beta_*\eta/2\), by adding and subtracting the mixed products. A map \(X\mapsto AXB\) has extended trace norm at most \(\|A\|\|B\|\), by the singular value decomposition. Hence the full generators differ by at most \((2+15N D^2\beta_*)\eta\) for \(\lambda_*\le1\). Variation of constants between two propagators gives distance at most the integrated generator difference, by trace norm contraction before and after the insertion. Take
\[
 \eta=\min\!\left\{1,\frac{\epsilon}{8(1+\mathcal T)(2+15N D^2\beta_*)}\right\},
 \qquad \kappa=\frac{\eta}{4N+4}.
\]
Then the comparison changes the final extended trace norm by at most \(\epsilon/8\). Both \(\eta\) and \(\kappa\) are inverse polynomial. Their choice has no effect on the sizes of the circuit or its time slots.

### Uniform quality of waiting wires

For \(G_0\) the clock evolves independently and is ignored. A data qubit before its preparation slot and a flag before its gate both wait under the unit pin \(|1\rangle\langle1|\) and start in state zero. For this single-site Hamiltonian the diagonal states are invariant as a set, since \(X,Y\) contacts give off-diagonal jumps and diagonal \(K_P\), and the \(Z\) contact is diagonal. The excitation probability obeys \(\dot p=u(1-p)-vp\) with \(u/v=e^{-\beta}\) by the filter identity, or directly by stationarity. Thus at any waiting time its state differs from zero preparation by at most \(2e^{-\beta}\) in trace norm. Waiting wires have had no prior use or coupling to one another. They are allocated at the outset and never reset.

Let \(\tau\) bound the duration of a whole physical layer, including releases and history restorations. Before the first layer the startup ramp is merely extra waiting. In the comparison model all gates within a layer remain on disjoint blocks, including their flags, with any idle or preparation occupying its own wire. Upon retirement a wire has no further effect on used registers by trace preservation. For a block of at most three qubits each contact generator has extended trace norm at most \(d_0^2+d_0^3\le2d_0^3\). Variation of constants against the isolated block evolution bounds the location error, including at most one waiting preparation or flag, by
\[
 p\le 2e^{-\beta}+18\tau d_0^3\lambda_*^2 .
\]
In the absence of bath errors the block implements precisely the indicated gate, because its initial flag is zero and its strong term and transport control realize the horizontal path above. A released wire remains zero under a diagonal ramp in isolation.

For example choose \(\beta_{\min}=\log(8Q)\), \(\beta_*=\beta_{\min}+1\), and \(\lambda_*=\min\{1,(72Q\tau d_0^3)^{-1/2}\}\). All inverse temperatures in this fixed interval and all independently chosen positive coupling amplitudes at most \(\lambda_*\) give \(p\le1/(2Q)\). This applies the threshold lemma. Every interaction order and strength bound is independent of \(N,\epsilon\). The comparison and coding estimates together leave more than sufficient room for the ideal circuit approximation below.

## A second realization with strictly local Hamiltonian couplings

Here is an alternative bath theorem for the same schedule. It also addresses locality if it is imposed on microscopic interactions. In this realization no inverse temperature cutoff at the cold end is needed. No Markov or secular approximation enters the argument.

Give each physical qubit \(i\), including every flag and clock bit, an independent reservoir initially at temperature \(T>0\), with Hamiltonian \(B_i\) and density matrix
\(\tau_i=e^{-B_i/T}/\operatorname{tr}(e^{-B_i/T})\).
Use energy units with Boltzmann constant one. The interaction \(V_i\) acts only on qubit \(i\) and its reservoir, is fixed throughout, and satisfies \(\|V_i\|\le g\). The physical Hamiltonian in this realization is the controlled system Hamiltonian plus \(\sum_i(B_i+V_i)\). The proof is uniform over finite reservoir sizes and spectra. For instance one can take spin chains of arbitrary length with bounded nearest-neighbor terms and couple each system qubit permanently to the first spin of its own chain by three nonzero Pauli products. Their coefficients can vary independently in an open set with absolute sum below \(g\). The argument permits energy exchange, dephasing and long memory. There is no need to turn a coupling off, drive a reservoir, prepare replacements or tune a recurrence time. The bounds persist for any limit of these finite-volume output distributions by continuity on the finite output alphabet.

For the analysis only, omit the weak history terms. Their summed norm is at most \(\eta\) at every instant, so integration of the relative evolution bounds the operator norm difference between joint propagators by \(\mathcal T\eta\). This estimate is independent of the reservoir Hamiltonians. On a purification it bounds the change in any output probability by at most \(2\mathcal T\eta\), by inserting and subtracting the cross term. The initial clock factors from the work qubits, and the clock and its reservoirs can now be ignored.

### Uniform storage for each unused qubit

From time zero up to the start of its release, a waiting site has the time-independent Hamiltonian
\[
  \Delta |1\rangle\langle1|+ B_i+V_i,\qquad \Delta>0
\]
and starts in \(|0\rangle\langle0|\otimes\tau_i\). Here \(\Delta=1\) is the waiting field, left symbolic to show its role. Write \(p\) for its excitation probability at any waiting time and \(e\) for the change in the mean of \(B_i\). Energy conservation gives \(\Delta p+e\le 2g\). Moreover \(e\ge -T\log 2\). To see this, the evolved joint state \(\rho\) has the entropy of \(\tau_i\) by unitary invariance. Its relative entropy to \((I/2)\otimes\tau_i\) is therefore \(\log 2+e/T\). For completeness, if the spectra of two density matrices are \(r_j\) and \(s_k>0\) with orthonormal eigenbases \(u_j,v_k\), sum
\(r_j\log(r_j/s_k)\ge r_j-s_k\)
with weights \(|\langle u_j,v_k\rangle|^2\), using the continuous convention at zero. Row and column sums equal one, proving nonnegativity of relative entropy. Consequently
\[
    p\le p_*=(2g+T\log 2)/\Delta.
\]
This bound does not accumulate over the waiting interval. The separation of different unused sites is exact in the comparison evolution.

Purify each initial reservoir locally with an inert reference. At release the joint unit vector decomposes as \(|0\rangle a+|1\rangle b\), with \(\|b\|^2=p\). For \(p_*<1\) its distance to \(|0\rangle a/\|a\|\) is \(\sqrt{2-2\sqrt{1-p}}\le\sqrt{2p_*}\). This projection defines a term of an expansion only. There is no such operation on the device.

### Fault counting with reservoir memory

Attach the bath and its reference to their own wire as spectators. Regard each elementary location now as a channel also on the attached spaces. For a first use, include the waiting output as a new input prepared by that location. A private gate flag, released just once, can be included the same way. Retain the bath of a live wire until the next use, including through idle locations. Tracing out a retired wire and its bath makes no difference since neither participates again. Single-site fields on retired wires and their baths can equivalently continue to act.

Let \(d\) bound the number of sites in a location including its private flags, and let \(u\) bound its duration including ramps and idles. The ideal extended location acts ideally on the circuit wires, carries the attached baths by free evolution and appends any normalized spectator states just constructed. In particular a spectator supplied at a first use is independent of all earlier locations in this ideal map. With \(V_i\) deleted during the location, the ideal gate on initialized flags is exact. With interactions present the joint unitary differs by at most \(udg\), by the same relative evolution estimate. Replacing at most \(d\) waiting vectors costs at most \(d\sqrt{2p_*}\) by telescoping. Thus the extended location differs from ideal by at most
\[
      2d\big(\sqrt{2p_*}+ug\big)
\]
in the extended trace norm used for circuit faults. Indeed for isometries \(A,D\) expand \(AXA^\dagger-DXD^\dagger\) by replacing one factor at a time, use \(\|UXW\|_1\le\|U\|\,\|X\|_1\,\|W\|\), and contract by partial trace. The estimates are unchanged by a reference system.

The disjoint gadget norm argument applies on these enlarged wires since exact gadget maps are channels on their full inputs, with parallel gadgets acting on disjoint spaces. For its correctness argument fix a good fault pattern and expand each faulty elementary map in a tensor basis of maps on its system legs and on its reservoir legs. Good elementary maps already factor. For every tensor term the entire reservoir contraction contributes only a scalar after tracing those outputs, and the system pattern has faults at most at the specified locations. Thus the same decoded proportionality holds by linearity. This expansion is used only for proportionality, never to estimate a norm. In particular no independence of successive errors on a wire and no bound depending on a reservoir dimension has been used.

Choose fixed \(g_0,T_0>0\) so that \(p_*<1\) and the last norm bound is below the circuit threshold at their upper endpoints. Such a choice exists by continuity at zero. These inequalities then hold for every \(0<g\le g_0\), \(0<T\le T_0\). The previous choice gives \(2\mathcal T\eta\le\epsilon/8\), which suffices for the comparison in this realization.

## Reduction of the isolated computation and total cost

We finish by explaining the use of polynomial-time isolated adiabatic solvability. We approximate the actual ideal computation, including its preparation and terminal measurement, to \(\epsilon/4\) in total variation. When an ideal target is specified by accuracy-dependent isolated algorithms, first use the isolated algorithm to accuracy \(\epsilon/4\). For a fixed ideal isolated evolution its own output law is the target and this first allocation is unnecessary.

Write the isolated Hamiltonian as a sum of Pauli strings \(P_j\) of bounded weight with real coefficients \(a_j(t)\). Expanding each bounded-order term costs a constant factor in summed norms. For clarity, the customary running time of an isolated computation of physical duration \(t_f\) is \(t_f\max_t\|H(t)\|\) as in [Aharonov et al.](https://arxiv.org/abs/quant-ph/0405098). On changing to a unit interval the Hamiltonian is multiplied by \(t_f\). On polynomially many qubits the number of distinct bounded-weight strings is polynomial, and each coefficient has absolute value bounded by the operator norm, by the normalized trace formula. Thus a polynomial bound on this running time suffices even if the physical duration and energy scale are not separately bounded. In normalized time let \(B\) be a polynomial bound on \(\sum_j |a_j(t)|\), and \(T\) the polynomial duration. A polynomial integrated bound with an efficiently available change of time works as well. On an interval of length \(s\), the time-ordered exponential and the ordered product of the rotations with angles \(\int a_j\) have identical constant and linear terms. Each remainder in operator norm is at most \((Bs)^2 e^{Bs}/2\) by the exponential series on ordered simplices or in the product. Thus \(r'\) equal intervals give error at most \((BT)^2 e^{BT/r'}/r'\). Products of unitaries incur at most the sum of the individual errors.

One need not require a polynomial bound on derivatives for this estimate. If the integrals are unavailable, use the average of \(k\) independent uniform evaluations on each interval times its length. The expected absolute error per coefficient integral is at most \(Bs/\sqrt{k}\) by variance, and the expected total is at most \(JBT/\sqrt{k}\) for \(J\) strings. This suffices by convexity with all randomness selected before the run. For finite-precision evaluation use a dyadic time mesh fine enough for the required coefficient accuracy and round the evaluations as well. In the bit model, a polynomial-time evaluator of a continuous control to \(p\) bits using time given by an approximation oracle reads only polynomially many bits of precision (precision requests cost their length in unary). Supplying common approximations within all requests for nearby arguments bounds the output difference by twice the evaluation tolerance. Thus a polynomial-bit time mesh suffices. For circuit existence alone the expected error bound also provides a fixed good selection. One can include the classical random bits, evaluation and gate selection in a unitary circuit by Hadamards, reversible Boolean gates with work space and controlled gates. For such an implementation evaluate on input strings of random bits and retain them to the end. Orthogonality gives exactly the desired mixture. An angle in binary needs only one controlled rotation per bit.

A Pauli rotation reduces by local changes of basis and a chain of controlled bit flips computing and uncomputing parity to a one-qubit rotation. For a controlled axis rotation change the target basis to the \(Z\) axis and use opposite half angles interleaved with two controlled bit flips. A phase on the control restores any relative phase. Multiple controls reduce to reversible AND. Preparation and readout circuits can be included, retaining all ancillary outputs. Equivalently, any fixed-dimensional gate can be reduced by successively clearing matrix entries with two-level rotations, and implementing these on basis pairs via reversible transpositions bringing the pair to words differing in a single bit. Such adjacent transpositions are multiply controlled bit flips, and the hypercube is connected.

Here is the commutator refinement argument for the finite alphabet. Work up to global phase. Strip the scalar phase from \(T_8\) and \(HT_8H\) to get the determinant-one \(Z,X\) axis rotations by \(\pi/4\). Their product has trace \(1+\sqrt{2}/2\). Its eigenangle divided by \(\pi\) is irrational since otherwise the trace would be an algebraic integer, whereas its quadratic norm is \(1/2\). Powers are dense on the circle of its axis by the pigeonhole principle applied to fractional parts. That axis has three nonzero components by Pauli multiplication. Conjugating by a Pauli gives a nonparallel axis. Rotating the second axis about the first supplies a third independent axis. The three one-parameter groups generate a neighborhood of the identity by the inverse function theorem and hence the connected group of determinant-one two-by-two unitaries. Compactness now supplies a constant finite net of words at any fixed sufficiently small starting tolerance.

For refinement a residual near identity is \(e^A\) with traceless skew-Hermitian \(A\) of norm \(O(u)\) at error \(u\). Using \([i v\cdot\sigma,i w\cdot\sigma]=-2i(v\times w)\cdot\sigma\), write \(A=[B',C']\) with both norms \(O(\sqrt u)\). The group commutator of their exponentials equals \(e^A+O(u^{3/2})\) by expanding to second order, the tails bounded by the exponential series. Replacing each exponential by a word within \(u\) preserves this order. Indeed \(VWV^\dagger W^\dagger-I=(VW-WV)V^\dagger W^\dagger\), and the numerator is the commutator of \(V-I,W-I\). Each step thus changes the error bound from \(u\) to \(C u^{3/2}\) with an absolute constant and multiplies length by at most five, using recursively approximated factors and their exact word inverses. Starting sufficiently small gives polynomial cost in the logarithm of inverse accuracy. All operations here are fixed-dimensional. With slack in the net and recursion constants one may approximate the residual to \(O(u^2)\), skip correction when its norm relative to identity is already \(O(u^{3/2})\), and otherwise use a coordinate vector least aligned with its axis to construct a perpendicular direction. The angle and vector calculations then require only polynomially many bits in \(\log(1/u)\).

The distance between measured distributions of pure states is at most the norm of their difference by Cauchy–Schwarz on differences of squared amplitudes. These estimates permit the circuit approximation budget with polynomial resources. The four contributions from any initial target approximation, circuit compilation, fault-tolerant simulation and the thermal comparison are bounded by \(\epsilon/4,\epsilon/4,\epsilon/4,\epsilon/8\), respectively. Their sum is at most \(7\epsilon/8\). The ground-state tracking estimate certifies the reference schedule separately and is not needed in this comparison. Classical postprocessing cannot increase total variation. There are only polynomially many wires, flags, clock bits and time slots, and recursive decoding is polynomial. All wires are present initially. The only measurement is the terminal readout.
