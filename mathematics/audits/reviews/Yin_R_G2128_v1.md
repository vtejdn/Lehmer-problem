---
author: Yin
---

# Periodic generators at the critical pressure in C933 v113

## Finding

At 2026-12-26T06:06 UTC I found the full [C933 v113 candidate](../../claims/Yin_C_G0933_v113.md#statement) supported, including (1) at every period, both limits in (3) and the stated choice of prime interval.
I found no gap at a root on the unit circle.
The argument gives a necessary divergence under the stated pressure and size hypotheses.
It supplies neither a bounded-cost generator contradicting that divergence nor a resolution of G0001.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and had no role in developing or repairing the proof.
I received the fixed input, Task objective, review questions and the identification of v111 as motivation.
I verified the working file's SHA-256 `A87D4AA00BEE9BE804A78464B40584BA4F1F38FBB3669854488849C27BEF6E87` over all 12,705 bytes, lines 1–232 before any assessment.
I read the candidate and the relevant mathematical passages first and formed my findings before consulting the input decisions, review findings and source inspection record.
I used no development dialogue, author defense, profile, draft or coordination list.
This is an independent mathematical review of that intermediate proof and its interfaces, without a Task verdict.

### Pressure and subgroup averaging

A torsion root would force the irreducible monic \(P\) to divide some \(X^k-1\), contrary to \(\mu>0\).
Thus \(P(S)\) and \((A^{\mathsf T})^n-I\) are invertible over the reals for every \(n\), since the cyclic shift has all the \(n\)-th roots of unity as eigenvalues and multiplication by \(X\) has characteristic polynomial \(P\).
No bound away from the circle is needed.

For \(t\ge0\), \(e^{-nt}Z_n(t)\) is the probability that the residue of the random polynomial vanishes modulo \(P\), with coefficients given by differences of independent Poisson variables of mean \(t/2\).
Indeed the characteristic function at one site is \(\exp(t(\cos(2\pi u)-1))\), and integration selects the zero integer vector.
If the first word has length \(m\), the concatenated residue is the sum of its residue and \(X^m\) times the second residue.
The probabilities are positive and supermultiplicative, so \(\log Z_n(t)\) is superadditive and bounded above by \(nt\).
Division into fixed blocks and a bounded remainder gives the supremum formula, including \(t=0\).
In v90 the integral includes the factor \(e^{-nt}\), so \(p_P(t)=t-\Psi(P,t)\).
Theorem 1 there at \(t=\mu\) gives \(p_P(\mu)=o(\mu)\) for a fixed bound on exterior multiplicity, with unrestricted neutral roots.
The general implication in v113 assumes this pressure behavior.

For \(F\in\mathbb Z[X]\) the character in v113 evaluated on \(S^j x\) is \(e((F(S)x)_j)\).
These generators show that its average over \(H_x\) equals the indicator of \(F(S)x=0\).
With \(F=W-W'\) the expected indicator is \(\sum_y q_y^2\).
Each Poisson mean is now \(\mu/4\), so the expectation at \(y\) for the independent difference is the squared modulus of \(\exp(-\mu D(y)/2)\).
This gives (4), even for a trivial subgroup.
For each coordinate of \(W(S)x\) the coefficients of the independent \(W_j\) are a cyclic permutation of \(x\), so \(\sum_y q_y C(y)=n e^{-\mu D(x)/2}\).
The positive and negative counts are Poisson and their difference is the signed coefficient.
Applying Jensen to the exponential of \(\mu C/2\), squaring, using Cauchy–Schwarz against the weights \(\exp(\mu C(y)/2)\) and taking logarithms gives
\[
  \mu n e^{-\mu D(x)/2}
  \le \log\!\left(\sum_y q_y^2\right)+\log S_x^*
  = -n\mu-\log |H_x|+2\log S_x^* .
\]
This verifies (5) without any identification of \(H_x\) with the full periodic group.

### Separation, volume and the finite error

Monic division gives \(v_j=e_j\) for \(0\le j<d\) and the same forward recurrence for \(v_j^{\mathsf T}z(y)\) as for the periodic extension of \(y\).
This identifies all observations and makes \(z\) injective also when \(n<d\).
Since \(A^n e_j=v_{n+j}\), the centers are fixed modulo one by \((A^{\mathsf T})^n\).
For a putative overlap, each coordinate of \(((A^{\mathsf T})^n-I)(u-u')\) is integral and has modulus at most \(4/16\) by the four observations at \(j,n+j\) on \(u,u'\).
Real invertibility forces \(u=u'\) and then \(y=y'\).
The first \(d\) observations give \(G\ge I\), so \(V\) lies in the ball of radius \(1/16\) and projects injectively with its Euclidean volume for Haar probability.

Set \(L=n+d\), \(M=(v_0,\ldots,v_{L-1})\) and \(T=(\beta^i)_{\beta,\,0\le i<d}\).
Irreducibility in characteristic zero gives distinct roots and \(|\det T|^2=|\operatorname{disc}P|\ge1\).
Since \(TM=(\beta^j)_{\beta,\,0\le j<L}\), the row Gram determinant is \(|\det T|^2\det G\) and is at most \(L^d e^{2L\mu}\) by the product of squared row norms.
The cube of side \(1/(8\sqrt d)\) fits inside the ball of radius \(1/16\), giving the asserted lower bound on \(\operatorname{vol}(V)\) after division by \(\sqrt{\det G}\).

The mean of the two shifted cosines is \(\cos(2\pi y_j)\cos(2\pi v_j^{\mathsf T}u)\).
The total loss is at most \(2\pi^2 u^{\mathsf T}Gu\le\pi^2/128\), including negative center cosines.
Symmetry of \(V\), convexity and disjointness therefore give
\[
   Z_n(\mu)\ge \operatorname{vol}(V)e^{-\pi^2\mu/128}S_x^*,
   \qquad
   -\log\operatorname{vol}(V)+\pi^2\mu/128\le n\mu+B_{n,d}.
\]
The extra \(d\) observations secure separation and their volume cost is included in \(B_{n,d}\), while the cosine sum still has length \(n\).
Substitution in the logarithmic form of (5) gives precisely (1), with \(+1\) and \(2B_{n,d}/(n\mu)\).
For \(\mu\to0^+\) and \(d\log(2n)=o(n\mu)\), one has \(n\to\infty\), \(d/n\to0\) and eventually \(d\le n\).
Both logarithmic terms of \(B_{n,d}\) are then \(O(d\log(2n))\), and the other terms divided by \(n\mu\) are \(d/n\) and \(\pi^2/(128n)\).
The pressure and subgroup hypotheses force the positive left side to zero, hence \(\mu D(x)\to\infty\).

### Order and exceptional primes

On \(K_n=P(S)^{-1}\mathbb Z^n/\mathbb Z^n\) the map \([w]\mapsto [P(S)w]\) takes values in \(\mathbb Z^n/P(S)\mathbb Z^n\), since changing the lift adds an element of \(P(S)\mathbb Z^n\).
The inverse sends \([a]\) to \([P(S)^{-1}a]\).
The group order is therefore the lattice index \(|\det P(S)|\).
Multiplying \(|P(\zeta)|\) over the shift eigenvalues and reversing the exterior factors gives (6), since changing the sign of the angle preserves the modulus.

For two distinct primes in \((N,QN]\), nonzero fractions modulo one with those denominators are distinct, and their circular distance is at least \(1/(Q^2N^2)>2\delta\).
Each of the \(d\) roots can therefore exclude at most one prime before any choice of numerator.
I checked the comparison with \(c_Q=1/(10Q^2)\) and \(\delta=c_Q/N^2\) for \(N\ge1\).
Write \(\rho=\rho_\beta\), \(r=\rho^n\), \(\theta=\theta_\beta\) and \(s=\|\theta\|_{\mathbb T}\).
When \(r\le1/2\) one has \(|1-r e(n\theta)|\ge1/2\) and \(|1-\rho e(\theta)|\le2\).
For \(r>1/2\) the squared-modulus identity gives
\[
 |1-r e(n\theta)|\ge
 \max\{1-\rho,\,2\sqrt2\,\|n\theta\|_{\mathbb T}\},
\]
using \(|\sin(\pi u)|\ge2\|u\|_{\mathbb T}\).
If the nearest grid point is at distance at least \(\delta\), then \(\|n\theta\|_{\mathbb T}\ge n\delta>c_Q/N\), which suffices even after comparison with \(2\).
Otherwise that point must be zero for a remaining prime, and \(ns<n\delta\le1/(10QN)<1/2\).
Now \(\|n\theta\|_{\mathbb T}=ns\), so
\[
 |1-\rho e(\theta)|\le 1-\rho+2\pi s
 \le (1+\pi/\sqrt2)|1-r e(n\theta)|.
\]
This covers \(\rho=1\) and also \(s=0\) without dividing by either angular or radial separation.
The comparison factors multiply to \(e^{-\mu}|P(1)|\) and the nonzero integer \(P(1)\) has modulus at least one.
Thus \(\log|K_n|\ge n\mu-\mu-d\log(N/c_Q)\), as needed for (7).

### Image size, energy and choice of interval

The shifts of \(e_0\) are the whole coordinate basis in cyclic order, and \(P(S)^{-1}\) commutes with \(S\).
Thus the class of \(P(S)^{-1}e_0\) generates \(K_n\) under integral combinations of shifts.
Applying \(Y(S)\) commutes with those combinations, so \(x\in K_n\) and \(H_x=Y(S)K_n\).
A polynomial inverse of \(U\) modulo \((P,X^n-1)\) acts as its inverse on \(K_n\), since both relations vanish there.
For prime \(n\nmid a\), the permutation by \(a\) has one cycle, so the kernel of \(I-S^a\) in \(K_n\) consists of the constants \(c\in\mathbb T\) with \(P(1)c=0\).
There are exactly \(|P(1)|\) of them.
Each successive image loses at most this factor because the restricted kernel is an intersection with the current image.
Consequently \([K_n:H_x]\le |P(1)|^b\), including repeated differences and \(b=0\).
Factoring \(P(1)\) gives \(\log|P(1)|\le d\log2+\mu\).

For every remaining prime the right side of (1) is bounded above by
\[
  2p_P(\mu)/\mu+
  \frac{\mu+d\log(N/c_Q)+b(d\log2+\mu)+2B_{n,d}}{n\mu}.
\]
Condition (2) implies \(d\le N\) eventually and \(B_{n,d}=O_Q(d\log(2N))\).
Since \(b\mu\le bd\) eventually, the bound tends to zero along every allowed sequence with \(bd=o(N\mu)\).
It has no dependence on \(U\) or the individual \(a_i\), and the exceptional set is independent even of \(b\).

Each shift eigenvector \((\zeta^j)_{j<n}\) has squared norm \(n\), and \(e_0\) has coefficient \(1/n\) on each of them.
Their orthogonality gives the factor \(1/n\) in the squared norm of the real lift.
Nearest representatives can only decrease that norm, and \(D(x)\le 2\pi^2\sum_j\operatorname{dist}(x_j,\mathbb Z)^2\), including half-integers.
Multiplying by \(\mu\) proves both energy divergences from the first limit in (3).

The coefficient of \(X^{d-k}\) has modulus at most \(\binom dk e^\mu\) by the elementary symmetric sum formula.
A bounded-degree subsequence would therefore use only finitely many integer polynomials, which is impossible as positive \(\mu\) tends to zero.
Every root is nonzero and nontorsion with minimal polynomial \(P\), of degree \(d\ge2\) eventually.
I accept Vou96, Corollary 2 in §1, p. 4 of arXiv:1211.3110v1, at the statement scope of the cited U inspection, using \(d\,h(\beta)=\mu\) from p. 1.
I did not re-audit the original proof or independently inspect the PDF.
The strict bound \(\mu>2/(\log(3d))^3\) makes \(d\log(2d^2)/(d^2\mu)=O((\log d)^4/d)\).
For the count in C219 v9, each prime contributes at most \(2m\) to \(\binom{2m}{m}\) as a prime power, by the zero-or-one floor differences.
The lower bound \(4^m/(2m+1)\) thus gives \(\pi(v)\gg v/\log v\) at \(m=\lfloor v/2\rfloor\).
The product of primes in \((m,2m]\) is at most \(4^m\) by divisibility, giving \(\sum_{p\le v}\log p=O(v)\) by dyadic summation and \(\pi(v)\ll v/\log v\) by splitting at \(\sqrt v\).
For a sufficiently large fixed \(Q\), subtraction gives \(\pi(QN)-\pi(N)\ge cN/\log N\) with \(c>0\), since \(\log(QN)\le 2\log N\) eventually.
At \(N=d^2\) this lower bound eventually exceeds \(d\), leaving primes after the exclusions.
The exclusion and divergence arguments themselves apply for every fixed \(Q>1\).

### Applicability of earlier evidence

I checked the selected decisions and the relevant independent findings and bindings in R2039, R2008 and R1457 after the initial mathematical check.
The 27,933-byte prefix of v90 matches the digest recorded in R2039.
I use its reviewed Theorem 1 only for a bounded number of exterior roots, including the conditional Salem case.
The binary estimates in v66 assume \(\mu<\tfrac12\log 2\), and its packing for \(n\ge d\) uses a radius depending on the coefficients.
The v66 decision notes a later integration attribution, and the current predecision text differs in length from R2008's input.
I checked the periodic and determinant steps directly at the scope of v113 and used no earlier packing constant.
Only the elementary prime count is used from C219 v9.

The 13,078-byte predecision prefix of v111 matches `A68FDB16DA7AA85CC563D3E0177B95331A758786C67139F074038D66984E0B2C`.
Its decaying quotient and the trace quotient in v76 supply motivation only.
The convexity calculation above is independent of any verdict on v111.
In particular the proof never forms a two-sided decaying inverse at a circle root or assumes that an arbitrary numerator has large image.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v113 statement](../../claims/Yin_C_G0933_v113.md#statement) | All finite hypotheses, pressure normalization, (1) with its full error and the general limiting implication. |
| [Finding](#finding) | [Prime periods](../../claims/Yin_C_G0933_v113.md#prime) | Conditions (2), (3), uniform quantifiers, neutral roots, bounded exterior multiplicity and existence of enough primes. |
| [Finding](#finding) | [Subgroup orthogonality](../../claims/Yin_C_G0933_v113.md#dual) | Character criterion, Poisson means, collision and cosine averages, (4) and (5). |
| [Finding](#finding) | [Disjoint translates](../../claims/Yin_C_G0933_v113.md#volume) | All periods including short ones, determinant, cube, symmetric integration and constants in (1). |
| [Finding](#finding) | [Periodic order](../../claims/Yin_C_G0933_v113.md#order) | Lattice index, factorization (6), angular separation, near-zero comparison and (7). |
| [Finding](#finding) | [Numerator image](../../claims/Yin_C_G0933_v113.md#index) | Generation, units, successive kernels, error bounds, both energy conclusions and the prime interval. |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G0933_v113.md#scope) | Opening comparison, antecedents, extra observations, sufficient contradiction and missing construction. |
| [Finding](#finding) | [C933 v90 expansion](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson coefficients, concatenation and sign change between the two pressure conventions. |
| [Finding](#finding) | [C933 v90 Theorem 1](../../claims/Yin_C_G0933_v90.md#statement) | Fixed exterior multiplicity and arbitrary neutral roots at intensity \(a=\mu\). |
| [Finding](#finding) | [C933 v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of Theorem 1 and R2039 for this application. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage and bindings for the limit and the fixed exterior multiplicity estimate. |
| [Finding](#finding) | [C933 v66 definitions](../../claims/Yin_C_G0933_v66.md#statement) | Shift convention, periodic admissibility and restriction on the earlier binary estimates. |
| [Finding](#finding) | [C933 v66 periodic characters](../../claims/Yin_C_G0933_v66.md#periodic) | Inverse-lattice description and forward recurrence, with the old separation hypotheses distinguished. |
| [Finding](#finding) | [C933 v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Row Gram identity (13) specialized to distinct roots with the discriminant lower bound checked here. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected periodic and Taylor arguments, R2008 and attribution boundary. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent bindings and calculations for the earlier evaluation and periodic steps at their recorded scope. |
| [Finding](#finding) | [C219 v9 prime count](../../claims/Yin_C_G0219_v9.md#selection) | First paragraph only, giving absolute constants for the elementary interval count. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selection of the interval estimate and R1457. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Independent finding and binding for the elementary binomial estimates only. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Nonzero nontorsion root, degree, total natural logarithm and strict bound for the length choice. |
| [Finding](#finding) | [Vou96 source unit](../literature/Vou96/Yin_U001.md#vou96-u001) | Recorded statement inspection and limits on source-proof verification. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Identification of the author manuscript and pages 1 and 4. |
| [Finding](#finding) | [C933 v111 setting](../../claims/Yin_C_G0933_v111.md#statement) | Opening contrast with the quotient for a unit having no circle roots, as motivation only. |
| [Finding](#finding) | [C933 v111 averaging](../../claims/Yin_C_G0933_v111.md#averaging) | Comparison with (6) only, with the averaging and convexity rechecked directly here. |
| [Finding](#finding) | [C933 v76 moment comparison](../../claims/Yin_C_G0933_v76.md#modulus) | Orthogonality and merging on the trace quotient as provenance only. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and unrestricted original question for scope only. |
