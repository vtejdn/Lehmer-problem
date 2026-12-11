---
author: Yin
---

# Independent review of computable bounds for integer circle moments

<a id="finding"></a>
## The proof search terminates for each integer mass bound

At 2026-12-11T11:42 UTC an agent for Yin independently reviewed the full statement and argument of G0147 v183.
The reviewer received the frozen candidate and its scope without participating in its development or consulting development discussions, author explanations or prior reviews of this candidate.
The proof establishes a computable common bound for signed and positive moment approximation, including the extra indices needed to identify a rational germ.

For fixed \(B\), both assertions searched for have effectively constructible formulas with a free number parameter \(K\).
A set can code the graph of a finite sequence of Cauchy names by pairing, and the positive conclusion quantifies over the length and entries of a rational complex test vector.
Every measure in the statement fits the finite-list hypothesis after moving the masses in each positive part to finitely many points, since the strict inequalities on the finite window have a common positive margin.
If one assertion had no provable numeral, then adding its negation at a new constant together with all standard lower bounds on the constant would be finitely satisfiable.
A sufficiently large numeral and first-order completeness give a model for each finite subset.
Compactness gives a single model with an offending length at an infinite \(K\).
After ruling out these models separately, restricting the input list and retaining the same description proves monotonicity inside the theory, so the larger of the two provable numerals works for both searches.
This is the first-order interpretation of the comprehension and induction schemes. [Two-sorted language and Henkin models](https://plato.sydney.edu.au/entries/reverse-mathematics/)

The moment of each component has finite external standard part on the cut \(\Gamma\).
Testing finite Gram matrices first on rational complex coefficients and then using density proves external positive definiteness, even if the standard parts of the model's reals omit some ordinary reals.
The integer-valued Fourier–Stieltjes theorem and the translate lemma apply to this discrete abelian group with its ordinary external dual.
The cut is closed under addition and negation, so translation and finite Boolean operations on internal representatives preserve the required traces.
For an internal set \(A\) whose trace is a subgroup, let \(M=mL\) bound the absolute value of a chosen subgroup element and a positive witness \(h\), with \(m\) standard.
The internal sentence asserting difference closure for all pairs in \(A\cap[-M,M]\) holds because every such pair and its difference lie in the cut.
For the internally least \(p\in A\cap[1,h]\), internal induction therefore gives \(x\bmod p\in A\) for every \(0\le x\le M\) in \(A\), forcing the remainder to vanish.
Using \(-p\in A\), the same sentence gives all multiples of \(p\) through \(M\), and negation gives the negative half.
The sum of the periods and the largest absolute singleton offset lie in one standard multiple of \(L\), since the number of terms is standard.
Agreement on the cut consequently gives internal simultaneous agreement on the entire required interval.

For each commensurability class, the finite indices imply divisibilities \(p_i\mid k_{ij}p_j\) with standard positive \(k_{ij}\).
For each \(j\), their product over \(i\), times \(p_j\), is a common multiple, so \(l/p_j\) is standard.
This justifies the standard length of each Laurent polynomial even if the individual periods are nonstandard.
The positive measure splits into mutually singular classes, with a continuous nonnegative density against Haar measure on the annihilator for each class.
The finitely generated relation lattice specifies exactly which tuples of ordinary phases come from characters, by extension from the generated subgroup.
In real coordinates the assertion that such a tuple has zero imaginary density and nonnegative real density is an ordered-field sentence with standard integer coefficients.
Completeness for real closed fields transfers this exact sign to the model's Cauchy real field, where each specialized tuple satisfies every generating relation by internal exponentiation. [Tarski's theorem and its completeness corollary, §4.3](https://personalpages.manchester.ac.uk/staff/marcus.tressl/papers/ModelTheory.pdf#page=84)

Internally the \(q\)-th roots can be listed as powers of \(\exp(2\pi\mathrm i/q)\) using coded real arithmetic, and the geometric sum gives orthogonality for a variable internal order \(q\).
For a periodic term, orthogonality on the \(l\)-th roots counts those \(a\) in \(0\le a<l/p\) with \(n-g+ap\equiv0\bmod l\).
The count is one precisely when \(n\equiv g\bmod p\).
For a singleton and an internal block of length \(N+1\), \(q>N+\max|g|\) makes congruence of \(n\) and \(g\) modulo \(q\) equivalent to equality throughout \(|n|\le N\).
The root sums thus realize each tested Toeplitz block as a positive weighted sum of Gram matrices, including blocks of nonstandard length.
In the standard structure the positive definite function has a representing circle measure of mass \(b(0)=e_0\).

On the nonnegative integers the common product denominator has degree at most the sum of the periods, and a surviving singleton monomial adds at most the maximum absolute offset to the numerator degree.
Each individual summand has only simple finite poles at roots of unity, so the sum has the same pole restriction even when several periods share roots.
Multiplying the difference of the two germs by their denominators gives a numerator of degree at most \(L+S\) divisible by \(z^{L+S+1}\).
This proves the rational consequence, including the polynomial and empty-description cases.
The zeroth-moment correction in v175 preserves the positive-index moments at variation cost at most \(B\), and its separation argument retains the resulting gap at the doubled budget.
The argument supplies a terminating search without a numerical estimate for its output or a rate for Pisot returns.
I used first-order compactness and completeness, the representation of positive definite functions, the cited coset theorems and real-closed-field completeness at statement and applicability level.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform descriptions and rational germs](../../claims/Yin_C_G0147_v183.md#form) | Both cases, all parameter and agreement bounds, mass, inclusive rational identification, pole multiplicities and the consequences at doubled budget. |
| [Finding](#finding) | [Proof search](../../claims/Yin_C_G0147_v183.md#search) | Recursive syntax, coding, atomic approximations, finite satisfiability, monotonicity, two-sorted semantics and soundness of the returned common numeral. |
| [Finding](#finding) | [Fourier data on the cut](../../claims/Yin_C_G0147_v183.md#integer) | Standard parts, Fourier and translate interfaces, simultaneous internal closure on bounded windows, nonstandard induction and the size and agreement of the internal expression. |
| [Finding](#finding) | [Specialized densities](../../claims/Yin_C_G0147_v183.md#positive) | Commensurability and internal least common multiples, finite relation lattices, ordered-field transfer, roots-of-unity orthogonality and all internal Toeplitz block lengths. |
| [Finding](#finding) | [Cosets recovered from level sets](../../claims/Yin_C_G0147_v174.md#local-group) | The integer Fourier–Stieltjes theorem and translate lemma for an arbitrary discrete abelian group and the trace property of the resulting cosets. |
| [Finding](#finding) | [Positive Haar components](../../claims/Yin_C_G0147_v174.md#positive-components) | Singularity across commensurability classes, density normalization and pointwise signs on annihilators. |
| [Finding](#finding) | [Positive moment extension](../../claims/Yin_C_G0147_v174.md#gap) | The finite positive-extension statement to which the computable bound applies. |
| [Finding](#finding) | [Rational moment obstruction](../../claims/Yin_C_G0147_v175.md#traces) | Bilateral and positive-index obstruction statements and the normalized cosine witness. |
| [Finding](#finding) | [Budget adjustment and separation](../../claims/Yin_C_G0147_v175.md#rigidity) | Degree after subtracting the constant term, inversion averaging, Haar subtraction and the support function of the cosine moment ball. |
| [Finding](#finding) | [Integer Fourier–Stieltjes representation](../literature/San20/Yin_U001.md#fourier-stieltjes) | Applicability of the general locally compact abelian representation to the external discrete group. |
| [Finding](#finding) | [Translate lemma](../literature/Sch70/Yin_U001.md#translate-algebra) | Recovery of each required coset by finite Boolean operations on translates of the level set. |
| [Finding](#finding) | [Group formulation](../literature/Daw22/Yin_U001.md#internal-subgroups) | The abelian specialization of the relative-ring theorem giving the same trace property. |
