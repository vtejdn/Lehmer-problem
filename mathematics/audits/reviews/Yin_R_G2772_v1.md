---
author: Yin
---

# Independent review of the spectral bound for alternating tridiagonal blocks

<a id="finding"></a>
## The strict bound holds for every finite chain

At 2026-12-29T22:28 UTC an isolated review agent for Yin checked the entire statement and proof of [G0989 v2](../../claims/Yin_C_G0989_v2.md#statement) before assessment, at SHA-256 `E1458FCA3D652B557DFE04CEB223810BB1A37B20ED974A58468D8254E772FA9E`.
The reviewer took no part in development and reported initial findings from the fixed text before checking its background links, without consulting earlier verdicts or development discussions.

The internal edge product is \(-1\), so the second term in the determinant recurrence has positive sign.
Substituting \(h_{k-1}=-h_k\) and \(tu_{k-2}-u_{k-3}=u_{k-1}\) gives the claimed \(q_k\), including \(q_2=t^2-h_2t-1\).
Restoring the last diagonal adds \(h_mq_{m-1}\), leaving \(tu_{m-1}\).
Deleting the first or last site gives the stated diagonal cofactors by reading from the opposite end.
In inverse positions \((1,m)\) and \((m,1)\) the respective minor products \((-1)^{m-1}\) and \(1\) acquire the common cofactor sign \((-1)^{m+1}\).
For \(m=2\) the resulting numerator matrix has rows \((t+\sigma,1)\) and \((-1,t-\sigma)\) over \(t^2\).

For \(t\in\mathbb C\) with \(|t|\ge2\) the reverse triangle inequality makes successive differences of \(|u_k|\) nondecreasing from one.
Thus \(tI-A\) is invertible for every block, both diagonal numerators have modulus at least one, and each absolute row sum is at most \(2/|t|\).
Zero endpoint values would force zero input and hence zero vector on every block.
At the leftmost block attaining the positive endpoint maximum \(M\), the left input \(a\) has \(|a|<M\) and the right input has modulus at most \(M\), for either join sign.
The output in row \(i\) of \(G_A(t)\) has modulus at most \(M-|G_{i1}|(M-|a|)<M\), even on the boundary circle or with both neighbors absent.

Since \(P(z)=\det((1+z^2)I-zJ)\) has constant term one, every root gives an eigenvalue by the stated trace map.
The exclusion of a real trace above two holds without any condition on the other traces.
Nonreal traces can occur.
Two length-two blocks with both initial signs positive and join sign negative give characteristic polynomial \((t^2-1)(t^2+1)+t^2\) by the same recurrence, with a negative root in \(t^2\).

The [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) and [signed path proposal](../../strategies/Yin_S_G0065.md#inertia) supply context only.
The proof uses elementary determinant and modulus calculations with no unresolved mathematical input or missing substantive attribution identified.
This review covers neither the development history nor Task completion and makes no assertion of historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0989_v2.md#origin) | Signed path setting and the proposed exceptional real trace. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0989_v2.md#statement) | Every positive finite block count, lengths at least two, independent initial and join signs, unchanged endpoint diagonals, complex spectrum and trace consequence. |
| [Finding](#finding) | [Endpoint resolvent](../../claims/Yin_C_G0989_v2.md#endpoints) | Modified and restored determinants for all complex parameters and all four inverse entries wherever defined. |
| [Finding](#finding) | [Maximum argument](../../claims/Yin_C_G0989_v2.md#maximum) | Modulus growth, invertibility, row bounds, exterior inputs and strict contradiction including a single block and the boundary circle. |
