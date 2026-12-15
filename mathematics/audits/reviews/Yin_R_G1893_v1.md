---
author: Yin
---

# Independent review of the two-copy Mahler bound and the obstruction to pairing by sign reversals

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T14:41 UTC I found the full [statement of C917 v192](../../claims/Yin_C_G0917_v192.md#statement) supported, including the conditional implication (2) to (3), the unconditional identities and the obstruction to pairing.
The estimate (2) remains a hypothesis.
This finding makes no Claim or Task decision.

I reviewed the working file for Yin as a separate AI agent with no role in proof development, no proposer dialogue and no contribution to a repair.
Before inspection I verified its SHA-256 as `A1183D729A7746497F2B2E0D412E5575E3CF83EAA32D19F2A113B5A0C3313322`.
This review covers the text before any later assessment was appended.
I received the fixed input and requested checks, read the governing rules and Task scope, and checked the argument and necessary mathematical passages first.
The candidate itself identifies earlier review relationships in its provenance.
I formed my own findings before consulting the dependency decisions and earlier review findings, then compared their actual bindings and checked the cited originals.
No earlier verdict supplies coverage of this proof.

### Arithmetic and normalizations

Monic division identifies the additive quotient with \(\mathbb Z^d\), and the companion matrix is unimodular since \(|p_0|=1\).
The full last column recovers every free coefficient, giving rank \(g\) on the reciprocal perturbation space in degree \(2g\).
This concerns the input, without claiming recovery from the matrices \(K_k\) or requiring preservation of degree under powers.
Evaluation at the nontorsion root excludes both a zero \(v_i\) and \(v_i=\pm v_j\) for distinct indices.

The Fourier image of \(\delta_0\) is the constant unit vector and paired translations have symbol \(2c_j\) in either inversion convention.
This gives the interval \([0,4n]\) and the factor \(e^{-nt}\) in (4).
In (5) the circle coordinate gives one Haar unitary with probability trace.
The finitely many circle zeros of \(P\) produce integrable logarithms and no spectral mass at zero, so both determinants give \(M(P)\).
For \(B=|P|^2\), the nonnegative difference \(Bw-1-\log(Bw)\) gives the lower bound \(2m(P)\) for the weight functional.
At \(w=(B+\epsilon)^{-1}\) its value is the integral of \(\log(B+\epsilon)-\epsilon/(B+\epsilon)\).
As \(\epsilon\downarrow0\), subtraction from a common upper bound gives monotone convergence for the logarithm and the bounded correction tends to zero almost everywhere.
Thus (5) has the correct half factor, with \(1/B\) admissible exactly when there are no circle zeros.

### The two tilted variances

The Fourier coefficient for an ordered word counts each signing with mass \(2^{-k}\).
Sign symmetry and the cosine difference give the single-copy integral \(D_J(i,j)/2\), so the two copies give \(D_J(i,j)^2/4\).
This verifies (6) including repetitions.
For even \(k=2r\) a constant word gives \(W_k>0\), and \(b^\top B_k b=4\|G_b F^r\|_2^2\).
This proves (7), with \(W_0=1\) and \(K_0=I\) by the power separation and torsion freeness.
The unit direction \(\mathbf 1/\sqrt n\) gives the asserted implication from the operator bound.

Surjectivity of the sum and difference map follows by halving on the torus, so the two output variables have product Haar law.
The sum of their cosine sums is \(2F\) and their difference is \(-2G\).
Half the expected squared difference gives \(2\int G^2e^{2tF}\) before normalization, with coefficient \(\mathbf 1^\top B_k\mathbf 1/2\) for \((2t)^k/k!\) in (9).
Boundedness at fixed \(n\) justifies the differentiations and absolutely convergent expansions.
Adding the two unnormalized quantities and dividing by \(Z(t)^2+Z(-t)^2\) gives (10) with factor two, without any symmetry of \(S\) in law.

For fixed \(0<T<1/8\), the discarded even orders satisfy \(k>n/4\) also for nonintegral cutoffs.
For \(a=2t|F|\le2Tn\), the exponential majorant relative to \(e^a\) has exponent at most
\[
 -\tfrac n4\log(1/(8T))+2Tn(1/(8T)-1)=-nc_T<0.
\]
Here \(4c_T=8T-1-\log(8T)>0\).
Using \(e^a\le2\cosh a\) and \(|G|\le n\) costs at most \(4n^2 e^{-nc_T}\) in (10).
The retained numerator costs at most \(4n\) times the corresponding denominator by (2) and (6).
All denominator terms are nonnegative, giving (12) throughout \([0,T]\).

Since \(v'(t)=-\mathbb E_{-t}S\), the derivative \(D'\) is the sum of the two tilted means.
The numerator in (13) is therefore \(2\int F e^{-2tG}\).
Inverting one variable annihilates the odd powers of \(G\), and each even coefficient is a sum of squares of real integrals.
Thus \(D'\ge0\), with \(D(0)=D'(0)=0\) by normalization and vanishing character means.
The positive tilt has weight at least \(1/2\), giving \(D''\le u''\le2A_n\) by nonnegativity of both variances.
Integration against \(2D'\) gives \((D')^2\le4A_nD\) without assuming \(D''\ge0\).
Writing the weighted variance as \(u''-w(D)D''\) leaves the integral of \(w(D)D''\) to bound.
In (14) the upper endpoint \(w(D)\sqrt D\) is bounded by the tail integral of \((-w'(q))\sqrt q\) from \(D\) to infinity.
The chain rule handles the remaining integral even where \(D'=0\), and the full integral is at most \(\int_0^\infty(1+q)e^{-2q}\,dq=3/4\).
The integrated correction is at most \(2\sqrt{A_n}\), hence contributes at most \(2t\sqrt{A_n}\) in (15) since \(u(0)=u'(0)=0\).
Dividing by \(n\) leaves \(2t^2\) as the upper bound because \(A_n/n\to4\) and \(\sqrt{A_n}/n\to0\).

### Transfer, endpoints and scope

For each fixed \(\eta\ge0\) and \(0<t<1/8\), functional calculus bounds the projection trace by \(e^{t\eta n/2-nt}Z_n(t)\).
The upper exponent is therefore \(-t+t\eta/2+2t^2\), with \(\log 0=-\infty\).
For the reverse comparison the original companion matrix has a separable characteristic polynomial, and its transpose acts in real block coordinates by scalings and rotation-dilations.
Each scaled block stays in its interval or disk for every \(0\le j<n\), including unit moduli.
The box of radius \(0<\delta<1/4\) projects injectively and the volume multiplier counts each nonreal pair twice, yielding \(c_P\delta^d e^{-nm(P)}\) for the projected body.
All \(n\) cosines there are at least \(\cos(2\pi\delta)\).
With \(P,t,\delta\) fixed, the prefactor contributes zero to the limiting logarithm per step.
Only then may \(\delta\) decrease to zero, giving the lower limit at least \(t-m(P)\).
Comparison with the upper limit gives \(m(P)\ge t-2t^2\).
Taking \(t\uparrow1/8\) in the resulting bounds gives \(-3/32+\eta/16\) and \(m(P)\ge3/32\).
No positive tail exponent at \(T=1/8\) or uniform volume constant in \(P\) is used.

For each eligible \(P\) one threshold must work simultaneously for all even \(0\le k\le n/4\) at each subsequent \(n\).
The threshold may vary with \(P\).
After removing zero roots either endpoint of modulus at least two forces \(m(f)\ge\log 2\), including the constant case.
With both endpoints units, sign normalization and monic factorization preserve multiplicities and give only factors with unit constant term.
A positive sum needs a factor with a root of modulus greater than one, so the premise for every eligible \(P\) suffices for the unrestricted contract.

### Scalar test and separating reversals

In (16) both expectations carry \(2^{-k}\), and the numerator additionally contains \((S'-S'')^2\).
Expansion gives exactly the three displayed products, including the negative mixed term and all odd moments.
At \(k=0\) the ratio is \(2M_2=n\).
For \(z^2-z-1\) the discriminant is five and the larger root exceeds one.
At \(n=3\) the vectors are \((1,0),(0,1),(1,1)\), so a signed triple returning to zero has one of each label, in six orders with two global signs.
Thus \(M_3=12/8\) there and stays positive for all larger windows.

Each marked product has two choices of signs, giving the minus sign and factor \(2^{k+1}\) in (17).
For the constructed words, divisibility and the two occurrences at \(d\) leave exactly \(0,2P,-2P\).
The zero class splits equally by independent endpoint choices.
Each nonzero class has the binomial count in (18) and marked product \(p_0\).
The opposite pair at zero in the first case and the indicated copy of \(\pm P\) in the others contain exactly one mark.
Indeed \(r_a+|p_a|\) occurrences of the needed sign are available at each nonzero interior coefficient in the latter cases.
Reversing twice restores the signing for a fixed choice, but the excess \(2p_0L_+\) has constant nonzero sign even across the stated fixed-length collections.
For \(P=z^2-z-1\), \(J=(0,1,1,2)\) and \(n\ge16\), the counts \(8,1,1\) give \(N_+=4,N_-=6\).
The unmarked returns to \((0,-1)\) and \((2,1)\) have three and two completions out of sixteen, giving \(D_J(0,2)=1/16\).
For fixed \(P\) the finite product of binomial ratios tends to one as the required multiplicities grow.
Hence \(L_+/L_0\to1/4\) and the relative imbalance tends to \(1/3\).
Some interior coefficient must be nonzero since \(z^d\pm1\) has only roots of unity, and choosing \(n\ge\max(d+1,4k)\) permits unbounded even lengths.

This obstruction concerns pairing inside the specified collections.
Negating the universal eventual estimate requires one eligible \(P\) with arbitrarily large \(n\) admitting some allowed even \(k\) with \(\mathbf 1^\top B_k\mathbf 1>8nW_k\).
One offending window alone defeats the all-window version, and a large Rayleigh quotient in another direction need not violate the scalar test.
The imbalance supplies no such weighted violation, and even a negation of the estimate would not by itself give a sequence with \(m(f)\to0^+\).

### Sources and earlier evidence

I checked the cited passages in the local editions and found the source coverage adequate for these uses.
I accept the abelian Fourier, scalar Jensen and determinant interfaces at the scopes below without re-auditing their foundational proofs.
The height normalization issue in Den09 does not affect the total measure, and Luc22 is used with the recorded correction to the spectral distribution on negative arguments.
Tok25 provides the finite graph comparison with positive couplings and distinguishable edge occurrences.
Its correlation inequality supplies no estimate (2) for this quotient.
I checked the bounded-weight identity and the real-block construction directly.
The self-reviews and the historical account below do not certify the exponential integral argument.
I found no applicable local erratum or outstanding source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v192.md#statement) | All hypotheses and conclusions, including eventual quantifiers, both limits, the conditional uniform gap and the unconditional assertions. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0917_v192.md#counts) | Ordered words, repetitions, the empty word, symmetry and positivity of the even denominators in (1). |
| [Finding](#finding) | [Operator and bounds](../../claims/Yin_C_G0917_v192.md#operator) | Haar law, canonical trace, (2), (3), the stronger norm premise and the unrestricted implication. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0917_v192.md#proof) | Entire derivation (4)–(15) and passage to the original polynomial and all integer inputs. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0917_v192.md#arithmetic) | Full quotient, observation rank, both operator conventions, logarithmic integrability and the weight domain. |
| [Finding](#finding) | [Quadratic form](../../claims/Yin_C_G0917_v192.md#rayleigh) | Fourier factors, symmetry, positivity, (6)–(7), zero order and the direction of the ones vector. |
| [Finding](#finding) | [Duplication](../../claims/Yin_C_G0917_v192.md#duplication) | Product Haar law, both tilt signs, differentiability, variance constants and even expansion in (8)–(10). |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G0917_v192.md#tail) | Relative exponential estimate, cutoff and both terms of the uniform bound in (11)–(12). |
| [Finding](#finding) | [Positive tilt](../../claims/Yin_C_G0917_v192.md#positive-tilt) | Sign of the derivative, weight change, endpoint term, integrations and the fixed-interval limit in (13)–(15). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v192.md#transfer) | Spectral bound for every nonnegative threshold, phase volume, limit order, constants and full factor reduction. |
| [Finding](#finding) | [Moment test](../../claims/Yin_C_G0917_v192.md#moment-test) | Exact returns, binomial formula (16), odd moments, integral example and negation of the eventual hypothesis. |
| [Finding](#finding) | [Switching](../../claims/Yin_C_G0917_v192.md#switching) | All marked counts (17)–(19), reversals, unions, admissible windows, example, limiting fraction and its scope. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0917_v192.md#provenance) | Mathematical roles of the cited sources, constructions and prior reviews. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and the two polynomial completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, unrestricted input class and distinction from a completion proof. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Comparison with the reciprocal degree restriction only, with no transfer of the perturbation theorem. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Definition of the reciprocal perturbation space and rational rank only. |
| [Finding](#finding) | [C575 v1 statement](../../claims/Yin_C_G0575_v1.md#statement) | Nonzero scalar on one Haar unitary, bounded positive weights with bounded inverses and attainment. |
| [Finding](#finding) | [C575 v1 argument](../../claims/Yin_C_G0575_v1.md#argument) | Only the scalar normalization and the proof of the unregularized infimum. |
| [Finding](#finding) | [Single Haar unitary](../../claims/Yin_C_G0575_v1.md#single-haar-formulation) | Probability trace and the null kernel for a nonzero polynomial. |
| [Finding](#finding) | [Weight identity](../../claims/Yin_C_G0575_v1.md#positive-weight-functional-and-the-elementary-identity) | Equation (1), regularized trial weights, convergence and the circle-zero restriction. |
| [Finding](#finding) | [C275 v1 setting](../../claims/Yin_C_G0275_v1.md#statement) | Identification of the fixed algebraic unit, order, matrix and total measure. |
| [Finding](#finding) | [C275 v1](../../claims/Yin_C_G0275_v1.md#actual-core-pointwise-fourier-obstruction) | Real blocks, phase control and determinant in (19) only, independent of the finite lattice estimates. |
| [Finding](#finding) | [C277 v1 setting](../../claims/Yin_C_G0277_v1.md#statement) | Companion action and Haar normalization, excluding any moment upper premise. |
| [Finding](#finding) | [C277 v1](../../claims/Yin_C_G0277_v1.md#linear-moment-necessary-cost) | Projection and cosine bound in (3)–(4) only, with the exponential comparison checked afresh. |
| [Finding](#finding) | [Den09 unit](../literature/Den09/Yin_U001.md#den09-u001) | Preprint version and inspection limits for the three conventions below. |
| [Finding](#finding) | [Haar and Fourier](../literature/Den09/Yin_U001.md#group-fourier-convention) | Trace, inversion and abelian symbols. |
| [Finding](#finding) | [Scalar measure](../literature/Den09/Yin_U001.md#mahler-measure) | Jensen normalization, leading coefficient and logarithmic singularities. |
| [Finding](#finding) | [Determinant](../literature/Den09/Yin_U001.md#fk-determinant) | Unmodified spectral logarithm with probability trace in (5). |
| [Finding](#finding) | [Height correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of division by degree. |
| [Finding](#finding) | [Luc22 unit](../literature/Luc22/Yin_U001.md#luc22-u001) | Preprint version, scalar convention and source limits. |
| [Finding](#finding) | [Kernel removal](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Corrected spectral distribution, absence of a kernel atom and equality for the scalar multiplier. |
| [Finding](#finding) | [Spectral correction](../literature/Luc22/Yin_U001.md#located-corrections) | F01 on the domain of Definition 14.11. |
| [Finding](#finding) | [Den09 original](../../literature/pdf/Den09.pdf) | arXiv:0905.0604v1, pp. 1–2 and 4–5, probability measure, determinant definition, equation (1) and Fourier trace computation. |
| [Finding](#finding) | [Luc22 original](../../literature/pdf/Luc22.pdf) | arXiv:1901.00827v2, p. 3, (1.2) and Theorem 2.1, and pp. 22–23, Definitions 14.11 and 14.14 with the stated correction. |
| [Finding](#finding) | [Tok25 original](../../literature/pdf/Tok25.pdf) | Journal of Statistical Physics 192 (2025), article 25, pp. 1–5, XY model, Theorem 1, Proposition 2.1, (2.4)–(2.5), (3.1) and the square of a difference as motivation only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the observation convention and rank scope for C910 v16. |
| [Finding](#finding) | [R757](Yin_R_G0757_v1.md#current-g432-complete-self-finding) | Self-review of C575 v1 at the scalar infimum and kernel interfaces. |
| [Finding](#finding) | [R533](Yin_R_G0533_v1.md#current-primitive-fourier-finding) | Self-review of the real-block volume in C275 v1. |
| [Finding](#finding) | [R534 current finding](Yin_R_G0534_v1.md#current-moment-poisson-finding) | Self-review of the continuous body and projection in C277 v1. |
| [Finding](#finding) | [R534 original account](Yin_R_G0534_v1.md#linear-moment-poisson-review) | Scope and wording of the separate L86 check. |
| [Finding](#finding) | [R534 historical finding](Yin_R_G0534_v1.md#historical-poisson-whole-finding) | Relationship recorded as unknown for L86, with no transfer of independence. |
