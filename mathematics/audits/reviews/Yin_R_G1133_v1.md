---
author: Yin
---

# Review of delay bounds and the least same-degree Pisot seed

<a id="finding"></a>
## Bounds for both signs and comparison with the least positive trace

At 2026-12-10T09:24 UTC, an agent outside the development of the proof independently examined both sections of the fixed claim and their cited interfaces.
The reviewer received the fixed material and the review scope without development dialogue, author explanations or previous review conclusions.
The arguments establish (1)–(3), including existence of both minima in (3).

For \(a=1/\theta\) and \(r=1/\sigma\), the unique interior zero of \(f^*\) is the simple point \(a\).
If \(f\) and \(f^*\) have a common root, irreducibility makes their quotient constant, excluding a Salem root of the return.
Otherwise the Blaschke factor in \(U\) cancels this pole, and reciprocity gives \(f(r)/f^*(r)=-\varepsilon/r^n\).
In the only case requiring an upper estimate, \(r>a\), the signs of \(U(0)\) and \(U(r)\) are the signs of \(c\) and \(\varepsilon\), respectively.
For opposite signs their pseudohyperbolic distance is at least \(|U(r)|\), giving the extra power of \(r\).
Both applications of the bound \((r-a)/(1-ar)\le r^2\) give \(\theta\le(1-r^3)/(r-r^2)=M+1\).
In the remaining case, clearing positive denominators in \((r-a)(1+rqa)\le r(1-ar)(r+qa)\) gives \(\theta\le M+1+q+q/\theta\).
The product of conjugate moduli gives \(q\le\theta\), including equality for a linear minimum.
The closed-disk bound also allows a constant \(U\).
For both Boyd identities, \((z^j f)^*=f^*\), so the delay is \(j+1\) and degree comparison gives the stated degrees.
The fixed-target unbounded family concerns available representatives, while a uniform bound for a least representative requires separate evidence.

For a minimizing interlacer \(C\), the codifferent element \(C(M)/S'(M)\) has positive conjugates \(c_i\) of sum \(t\).
At \(M\), \(g_k(M)=4(M+2)\sinh^2(k\log(\sigma)/2)\) increases to infinity.
For \(k\ge2\) the hyperbolic sine recurrence bounds the ratio of successive terms by \(M+2\), including equality at \(k=2\).
Together with the separate \(k=1\) estimate, this bounds the first crossing for every \(c_m>0\).
At each interior trace, nontorsion gives \(0<2-D_k(x_i)\le4\).
The monic remainder has coefficient \([x^{m-1}]p=\sum_i c_i g_k(x_i)=q-1\), and reversing the correction to \(P\) gives the required return.
With \(H=S/(x-M)\), the simplex residue is \(p(x_i)/H'(x_i)=(x_i-M)c_i g_k(x_i)>0\).
The factor \(x_i+2\) cancels in the endpoint sum, bounding it by \(4(M_0+2)t\), whereas \(q\ge1+(B-16)t>4(M_0+2)t\).
Thus the constructed integral polynomial satisfies the strict Pisot criterion and has \(2\le q\le1+Kt\).

Conversely, the trace denominator of \(zf+f^*=(z+1)P\) after removing \(z+1\) is precisely \(S\), so the interlacing numerator gives \(t\le j\).
Differentiating \(U\) at zero gives \(U'(0)=a u_1-(1-a^2)q\).
Schwarz–Pick bounds its modulus by \(1-q^2a^2\), yielding the stated estimate for \(j\) after using \(1-q/\theta=(\theta-q)/\theta\).
Since \(q\ge2\), this yields \(t\le(5/2)(M_0+2)q\).
For the minimum over exterior roots, all representatives have \(\theta\ge q_{\min}\), and any representative realizing \(q_{\min}\) has \(\theta\le q_{\min}+M_0+2\).
Finiteness at bounded degree and measure gives attainment.

Finally, at the minimizing interlacer the sum in the cited discriminant inequality is \(t\), and the nonzero integers \(S(2),S(-2)\) give \(E\ge1\).
Every positive power of the Salem root preserves its degree because Galois transitivity would carry a collision to one at its unique largest modulus.
The cited determinant bound therefore applies with power index at least one and gives the asserted fixed-prime bound on a bounded measure interval.
The review checked the applications of the cited results at the indicated scopes and used the recorded statement of Boyd's theorem without auditing its original proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Delay and sign](../../claims/Yin_C_G0914_v1.md#delay-and-sign) | Complete statement and argument for (1) and (2), including both Boyd representations. |
| [Finding](#finding) | [Least seed and trace](../../claims/Yin_C_G0914_v1.md#seed-and-trace) | Complete statement and argument for (3), attainment and the final discriminant and resultant applications. |
| [Finding](#finding) | [Both Boyd signs](../literature/MS12b/Yin_U001.md#ms12b-u001) | Source statement of the two cofactor identities and the Pisot-polynomial convention. |
| [Finding](#finding) | [Unbounded representatives](../../claims/Yin_C_G0901_v577.md#statement) | Existence at a fixed target in the positive Boyd identity. |
| [Finding](#finding) | [Two-point estimate](../../claims/Yin_C_G0345_v4.md#two-points) | Earlier excess bounds when the constant is positive and at least two. |
| [Finding](#finding) | [Trace minimum](../../ledger/Yin_L_G0462_v135.md#minimum) | Residues, coefficient and codifferent trace correspondence. |
| [Finding](#finding) | [Small-excess construction](../../claims/Yin_C_G0345_v34.md#interlacer) | Earlier asymptotic choice of constant for shrinking Salem inputs. |
| [Finding](#finding) | [Remainder construction](../../ledger/Yin_L_G0462_v135.md#seed) | Integral remainder, constant coefficient and reciprocal identity. |
| [Finding](#finding) | [Inverse simplex](../../claims/Yin_C_G0345_v4.md#simplex) | Residue signs and strict endpoint condition for a Pisot minimum. |
| [Finding](#finding) | [Integral numerator](../../claims/Yin_C_G0345_v7.md#trace) | Denominator \(S\), interlacing and leading coefficient \(j\). |
| [Finding](#finding) | [Trace discriminant](../../claims/Yin_C_G0904_v71.md#size) | Application of (5) at the minimizing interlacer. |
| [Finding](#finding) | [Moment variation](../../claims/Yin_C_G0904_v205.md#transport) | Related variation estimate at a powered minimum. |
| [Finding](#finding) | [Two-block determinant](../../claims/Yin_C_G0911_v3.md#critical-index) | Fixed-prime bound on the normalized mixed resultant. |
