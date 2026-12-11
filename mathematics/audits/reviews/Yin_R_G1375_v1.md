---
author: Yin
---

# Independent review of the moving costs for squared Salem completions

At 2026-12-11T04:20 UTC a reviewer for Yin checked all four sections of the fixed G0147 v122 claim and their direct interfaces.
The reviewer previously reviewed the v105 interlacer construction and the v110 cost formulation.
The present review was separate from the development of the squared family and used the fixed proof and its dependencies.

<a id="finding"></a>
## The Pisot seed, the linear loss of occupied gaps and the powered grid

The stated sequence of squared Salem numbers has full trace degrees \(d_n\to\infty\), with all three minimum costs bounded below by \(c d_n\) and strict cost at most \(d_n/2+O(1)\).
The centered dyadic norm and the genuine first dyadic logarithmic coefficient of these squared minima are uniformly bounded.
The more general upper bound for the \(b\)-th powers holds with \(b\) fixed, with error depending on the seed and \(b\).

I independently formed \((z-3)h\), applied the reversal and primitive integer reduction at each degree, and obtained all twelve pairs in the claim and final constant \(1\).
A circle root persists into the next polynomial because the reciprocal of a real polynomial has the same circle roots and division by \(z\) preserves them.
The terminal constant consequently rules out such a root throughout.
After orienting a step, Rouché applied to \(a_k p-a_0p^*\) shows that the oriented polynomial has one more interior root than the successor.
If that step reversed its input of degree \(k\), the original interior count is \(k-1\) minus the successor's interior count.
The resulting interior counts, in order of increasing degree one through twelve, were \(1,2,3,4,5,6,7,8,0,9,1,10\).
Removing the exterior root \(3\) leaves ten interior roots and one exterior root.
I obtained \(h(5/3)=-907147/177147\) and \(h(17/10)=304849923443/10^{11}\), locating this last root on the required positive interval.
Any monic integer factor supported in the open disk would have nonzero integer constant of modulus less than one, proving irreducibility.
The unequal exterior and interior counts exclude reciprocity.

Logarithmic differentiation at the two endpoints gives \(D\log h=6\) at both and \(D^3\log h=-240,-48\) at \(+1,-1\).
The phase coefficients are therefore \(2\cdot6-11=1\) and \(-D^3\log h/3=80,16\).
The parity \(n+11\) even gives phase zero modulo \(2\pi\) at both starting points for \(z^n h/h^*\).
The positive cubic residual, uniform on a sufficiently small fixed neighborhood, puts both true solutions strictly on the same side of each reference point.
The derivative is at least \(n/2\); thus the displacements are \(O_h((t_j^0)^3/n)\), including at the smallest \(j\).
After squaring, \(\epsilon e^{it}\) is at \(t/\pi\) in turns on either branch.
The grid centers differ by \(2/(n+c_0)\), so a sufficiently small fixed \(\delta\) makes their closed intervals disjoint.
None crosses its integral multiple of \(1/N\), while all its points satisfy (3).
The fixed-seed completion supplies bounded total cyclotomic degree, so discarding a bounded number of indices leaves two Salem conjugates at each surviving index.
Transporting a collision of powers to the unique largest-modulus conjugate rules it out.
In particular the squared endpoints of each interval are distinct and \(2d_n=n+O_h(1)\).

Powering the full primitive orbit of order \(q\) by \(N\) gives the uniform primitive orbit at \(Q=q/\gcd(q,N)\): reduction of units onto the divisor \(Q\) is surjective and \(N/\gcd(q,N)\) is invertible there.
The strict lower cutoff on \(\|Nt\|\) eliminates \(Q=1\).
For \(Q\ge1/\eta\), inclusion-exclusion in the two end intervals has error \(O(2^{\omega(Q)})\), and \(2^{\omega(Q)}\sqrt Q/\varphi(Q)\) is absolutely bounded by multiplying its local factors.
Thus at most \(O(\sqrt\eta)\) of any complete orbit occurs in the observed set, also after taking a union with multiplicities.

Absorbing exceptional directions preserves the vector and its endpoint conditions.
The cofactor and arrow-deletion proofs of the gap criterion apply to any irreducible Salem trace denominator: positivity puts the first deletion strictly above \(-2\) and at most two, while interlacing and coprimality put the integral complement's simple roots in distinct open gaps.
Only these structural facts from the earlier census are needed here.
The reciprocal lift of such a complement counts at most \(2d_n\) torsion points with multiplicity.
It therefore meets at most \(O_h(d_n\delta^{3/2})\) of the disjoint intervals.
Every remaining interval contains a gap between consecutive compact nodes, since it is bracketed by distinct Salem nodes and the trace map is strictly monotone there.
These are distinct empty gaps, and their number is at least \(\delta n/2\) after fixing small \(\delta\) and taking large \(n\).
Since an integral complement of degree \(d_n-r\) leaves exactly \(r-1\) of the \(d_n-1\) open gaps empty, this proves the lower bound for either seed sign at arbitrary finite norm.

For the upper bound one fixed even multiple \(T\) contains all possible cyclotomic orders of the fixed-seed completions as divisors.
Each open \(m\)-grid arc has a preimage of length \(2\pi/(bm)\), on which the phase changes by strictly more than \(2\pi\) because \(bm\le n-8\).
Its root has a \(b\)-th power inside the target arc; every cyclotomic image would be on the grid since its order divides \(m\).
The open end arcs supply compact nodes on both sides of the extreme internal grid points, and an irrational Salem direction cannot coincide with a grid point.
The \(m/2-1\) internal grid traces are the roots of the monic integral \(U_{m/2-1}(y/2)\) and occupy distinct internal gaps.
The empty-final-gap construction realizes this complement by negative-constant seeds at every sufficiently large absolute norm for each fixed output.
With \(m=T\lfloor(n-8)/(bT)\rfloor=n/b+O_{h,b}(1)\), its cost gives the claimed bound, including bounded cost before squaring.

Finally the even degree of \(A_n\) gives \(A_{n,[2]}(w^2)=A_n(w)A_n(-w)\), of coefficient length at most \(4\ell(h)^2\).
Its cyclotomic part still has bounded total degree when repeated image roots are counted.
Jensen and the positive-part identity give the squared Salem minimum a bounded centered log norm after subtracting that cofactor.
Power averaging and the triangle inequality bound the centered log norm of its doubling quotient by three times the original bound.
The first-coefficient estimate then applies with sum of measures \(3\log\tau_n\), bounded on the stated interval.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Squared family](../../claims/Yin_C_G0147_v122.md#statement) | Fixed positive interval, full degrees, three costs, realized strict upper bound and change from the unsquared input. |
| [Finding](#finding) | [Two endpoint branches](../../claims/Yin_C_G0147_v122.md#fold) | Phase parity, derivative, same-sided cubic displacement, normalization in turns and disjoint squared intervals. |
| [Finding](#finding) | [Torsion packets](../../claims/Yin_C_G0147_v122.md#packets) | Orbit projection, coprime count, endpoint multiplicity, occupied gaps and the linear lower bound. |
| [Finding](#finding) | [Explicit seed and upper estimates](../../claims/Yin_C_G0147_v122.md#seed) | Entire Schur table, Pisot status, endpoint jets, powered grids for fixed \(b\), and bounded genuine dyadic data. |
| [Finding](#finding) | [Fixed-seed completion](../../claims/Yin_C_G0147_v26.md#seed) | Salem factor and limit, uniformly bounded cyclotomic orders and total cofactor degree for the fixed seed. |
| [Finding](#finding) | [Phase grid](../../claims/Yin_C_G0147_v116.md#grid) | Strict phase derivative, compact nodes on both ends and the unsquared grid construction. |
| [Finding](#finding) | [Cost and gap criterion](../../claims/Yin_C_G0147_v110.md#costs) | Fixed complete reduced denominator, simple torsion traces, spectral endpoints and counting gaps. |
| [Finding](#finding) | [Absorption](../../claims/Yin_C_G0147_v109.md#complement) | Passing from exceptional-degree cost to a plane with an integral complement without changing the trace vector. |
| [Finding](#finding) | [Specified interlacer](../../claims/Yin_C_G0147_v105.md#interlacer) | Genuine scalable realization when the last gap is empty. |
| [Finding](#finding) | [Power averaging](../../claims/Yin_C_G0147_v87.md#row) | Transfer of centered log norms to a full square. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0147_v95.md#weighted) | Uniform coefficient estimate for the uncorrected dyadic quotient on the bounded interval. |
