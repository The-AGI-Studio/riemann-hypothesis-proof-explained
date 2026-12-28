# Two error bounds from a common count of ordered pairs

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working calculation, 28 December 2026. [Source register and conditions](two-errors-map-20261228.md). [Previous school chapter](school-defect.md). The finite deductions below are an alternative to the corresponding part of the shorter formalization. We retain its analytic and arithmetic inputs, stated explicitly. No claim of a new result about zeros or of historical priority is intended.

## Statement

Use one admissible filling datum in the shorter development over a CM field containing a primitive 5040th root of unity. Let $`G=G_0\times G_1`$ be the finite reduction group and $`H\le G`$ the reduced Bessel subgroup. Let $`u>0`$ be the source dimension and $`I=|H|u`$. Write $`k`$ for the rank, $`f`$ for the number of infinite places, $`m=kf`$, $`\tau=b^{m/4}`$ and $`M=p_0p_1`$ for the level. Here m is **not** the number of lifts. For each i put $`j=1-i`$, let $`\phi:G_i\to G`$ insert the identity at j and set

```math
\Omega=\{s\in G:s_j=h_j\text{ for some }h\in H\}=H\phi(G_i).
```

Indeed $`h^{-1}s`$ is trivial at j precisely when $`s_j=h_j`$. A representation $`\rho`$ and a scaled map P supply the amplitude blocks of the source. Put

```math
P_s=P^*\rho(s)P,\quad B_s=\text{the Bessel block operator},\quad E_s=P_s-B_s .
```

The norm below is the Hilbert–Schmidt norm. Given the inputs in §§1–3, set

```math
\lambda=\tau^{-10}\left(\sqrt{k+1}+\frac1{2\tau}\right)^2
 \le (k+2)\tau^{-10}\le b^{-2m}\le b^{-12}.
```

Then

```math
\boxed{\sum_{s\in\Omega}\|E_s\|^2\le I\lambda.}\tag{U}
```

The right covariance on H gives $`\|P^*P-I_u\|^2\le u\lambda`$, where $`I_u`$ is the identity map. If the action is unitary, for **every** central idempotent $`c=\sum_{t\in G_i}c_t[t]`$ in the complex group algebra,

```math
\boxed{\left\|\sum_{t\in G_i}c_t E_{\phi(t)}\right\|^2\le u\lambda.}\tag{W}
```

The rightmost $`b^{-12}`$ gives the two exact page 38 requirements. The smaller factor $`\lambda`$ is our deduction, not the printed conclusion of the Lean source. No smallness condition on $`c_1`$ is needed until the separate trace estimate.

## 1. From the matrix error to one region of remaining terms

By the amplitude-block identity, each entry of $`E_s`$, up to conjugation, is the full off-Bessel amplitude at that row and column divided by the positive unipotent covolume $`\nu`$. This follows by splitting the absolutely summable amplitude into Bessel and complementary terms, then subtracting the Bessel contribution. Squared norms therefore acquire exactly $`\nu^{-2}`$.

On $`\Omega`$ the model element h fixes the first frame vector at every chosen place above $`p_j`$. If a scalar multiple of another model element gives s, comparison of this vector's leading coefficient forces each reduction of the scalar there to be 1. Rank-one level freeness forces such an integral norm-one scalar to be 1. The classification used in SquareExpansion.lean 519–547 now applies. Off-Bessel terms outside the stable remaining set T either have disagreeing characters and cancel as a stable sum, or have agreeing characters and would give an excluded norm-one occurrence. Thus the full complementary amplitudes are exactly the full amplitudes of T. This uses the arithmetic classification, not simple termwise vanishing.

Also the fixed vector witnesses a nonzero intersection of the frame with its image at each of those places and their conjugates. Consequently the meeting product is at least $`z=p_j^{2f}`$. The primes differ by at most a factor b, so $`p_j^2\ge M/b`$ and $`z\ge(M/b)^f`$. These are the two uses of the same j. Do not replace it by i in the definition of $`\Omega`$.

## 2. Count all cut pairs together

Here are the lower-level inputs, in the normalization needed for the calculation. Their exact sources are in the register.

* $`b\ge1000,\ 1000(2\varrho+2)\le k,\ f\ge1,\ b^{19}\le M\le b^{23}`$. Write J for the main second moment. We have $`J\le(M/b^6)^m I`$, and every cell moment is at most J. Below the top cell the moment is $`I/\tau^{16}`$.
* For fixed classes $`a,d`$ and $`s\in\Omega`$, the cut amplitude on T has norm at most $`\nu\sum_\gamma w_\gamma`$ over the near representatives of that block. The sizes are nonnegative and

```math
w_\gamma^2\le\frac{\tau^4D_\gamma}{n_p G_\gamma^k},
```

where $`D_\gamma`$ is the cell moment, $`G_\gamma>0`$ its gauge and $`n_p>0`$ the pair-count scale. This is the stable amplitude majorant of Size.lean 746–773.
* Each ordered pair of these representatives is near and over an agreeing block. Its pair discriminant $`\Delta\ge1`$ and common-link deficiency $`l=k-\dim(\text{commonLink})`$ obey the bounded-discriminant cutoff of Sum.lean 89–150. For each possible l, the sum of $`\Delta^{-k}`$ over those bounded pairs, **including the sum over both classes**, is at most $`n_p\tau^{l+2}`$. The count is available through the shape parameter cubed. Every occurring l is within that range and is between 0 and k. The count itself comes from a lattice sum at rank $`k-l`$. The bound $`(\#\text{classes}/N^{kf})\tau^{l+1}`$ there is multiplied by $`|H|\tau`$ in the passage to pairs, giving precisely $`n_p\tau^{l+2}`$.
* Let q denote the link corank of the pair. It is zero exactly for equal links. The rank inequality gives $`l\le q+1`$, improved to $`l\le q`$ for a lower first cell. For equal links the two individual discriminants vanish together, so the cells are both lower or both top. The gain inequality is

```math
(\Delta\,v)^2\le G_\gamma G_{\gamma'},\quad
 v=\begin{cases}
 1& q=0,\ \text{lower},\\
 z& q=0,\ \text{top},\\
 (M/2)^{qf}&q>0 .
 \end{cases}
```

These cases follow from Gain.lean 826–832 and the rank and vanishing tests in Sum.lean 405–445, 470–489. Individual discriminants are not the positive pair discriminant.

Apply the stable amplitude majorant directly to T. Square it and sum over the selected blocks, dividing by $`\nu^2`$. The result is bounded by the sum of $`w_\gamma w_{\gamma'}`$ over **all ordered pairs** in those blocks. No cancellation of a cross term has been assumed. For fixed $`a,d`$, forgetting s is injective on these tagged pairs since the first term already determines s. Nonnegative series may be rearranged by taking suprema of finite partial sums. There is no factor counting the number of reductions.

If D bounds the two cell moments, multiplication followed by a square root gives

```math
w_\gamma w_{\gamma'}\le
 \frac{\tau^4D}{n_p v^k}\Delta^{-k}
 =\frac{\tau^{l+6}D/v^k}{n_p\tau^{l+2}}\Delta^{-k}.
```

The key is to give the numerator **one** upper bound before summing. It is $`I/\tau^{10}`$ in all three cases.

1. Equal links, lower cells. Here $`l=0,\ v=1`$. Take $`D=I/\tau^{16}`$. The numerator is exactly $`I/\tau^{10}`$.
2. Equal links, top cells. Here $`l\le1`$. With $`D=J`$ the numerator is at most

```math
\tau^7 J/z^k\le\tau^7(M/b^6)^m I/(M/b)^m
 =\tau^7 b^{-5m} I=I/\tau^{13}.
```

3. Different links. With $`D=J`$ and $`l\le q+1`$, put $`X=\tau(2/M)^m`$. Since $`\tau\le\tau^4=b^m`$ and $`M\ge2b`$, we have $`0<X\le1`$. Thus $`X^q\le X`$ for $`q\ge1`$, and the numerator is at most

```math
\tau^7 X^q J\le\tau^8 (2/M)^m (M/b^6)^m I
 \le\tau^8 b^{-5m}I=I/\tau^{12}.
```

Here $`2\le b`$. All three estimates use the very same $`I,\tau,M`$.

For a fixed l use the inverse-discriminant count **once**. The factor $`n_p\tau^{l+2}`$ cancels and the result is at most $`I/\tau^{10}`$. There are at most $`k+1`$ possible l. For the normalized cut sum of squares C we have proved

```math
C\le(k+1)I/\tau^{10}.
```

This restricted argument does not need to split the amplitude into separate link pieces before applying the stable bound. The link geometry remains essential for the gain inequality. This simplification would be invalid without the meeting condition in case 2.

## 3. Restore the full amplitudes

Let $`r=2\varrho+k+1`$ be the matrix size. For fixed input class and reduction the row sum of full-minus-cut block norms is at most

```math
\nu/(2b^{k^3 f}).
```

This input follows by subtracting the integrals using absolute summability, bounding the norm by the integral of the norm, summing over output classes and applying the kernel tail majorant of AmplitudeSums.lean 606–628. The bound on that majorant is an analytic input. The sum of squares of the row norms is at most the square of their sum. Write Q for the normalized total squared error from restoring the cut. Since there are at most I input classes, even using all moves gives

```math
Q\le \frac{I|G|}{4 b^{2 k^3 f}} .
```

Each general linear group has at most as many matrices as the full matrix space. Hence $`|G|\le M^{r^2 f}\le b^{23r^2 f}`$. The actual rank assumptions give $`r\le2k`$ and $`k\ge2000`$, so

```math
2k^3-23r^2\ge k^2(2k-92)\ge 3k.
```

We get $`Q\le I/(4 b^{3m})=I/(4\tau^{12})`$. This keeps the rank dependence before Size.lean 169–178 relaxes it to 40.

Concatenate all normalized blocks. The triangle inequality for the cut list plus its correction yields

```math
\sqrt{\sum_{s\in\Omega}\|E_s\|^2}
 \le\sqrt C+\sqrt Q
 \le\sqrt I\,\tau^{-5}\left(\sqrt{k+1}+1/(2\tau)\right).
```

This proves (U). To check the simplification of $`\lambda`$, $`b\ge1000`$, $`f\ge1`$ imply $`\tau\ge4^k\ge2(k+1)`$ for $`k\ge1`$, the last comparison by induction starting at 1. Thus $`\sqrt{k+1}/\tau+1/(4\tau^2)\le1/2+1/4<1`$ and $`k+2\le\tau^2`$. Finally $`\tau^{-8}=b^{-2m}\le b^{-12}`$ since $`m\ge6`$.

## 4. The two repetitions on H

The Bessel map is a unitary representation on H, extended by zero outside it. We use the source's right covariance $`P_{sh}=P_s B_h`$ for $`h\in H`$, established from the amplitude columns at Moments.lean 298–336. In particular $`E_h=(P^*P-I_u)B_h`$, whose norm is unchanged by the right unitary. Keeping just H in (U) and cancelling $`|H|\ge1`$ proves the identity-defect bound without requiring the left covariance.

For (W), assume the action is unitary. Then $`P_s^*=P_{s^{-1}}`$ and $`B_s^*=B_{s^{-1}}`$. Right covariance immediately gives the left relation by taking adjoints:

```math
P_{hs}=(P_{s^{-1}h^{-1}})^*=(P_{s^{-1}}B_{h^{-1}})^*=B_hP_s .
```

Also $`B_{hs}=B_hB_s`$ even when $`s\notin H`$, since then both sides vanish. Therefore $`E_{hs}=B_h E_s`$. This route uses only the compressed operators. One need not first prove an intertwining relation between the two ambient spaces.

## 5. The weighted estimate, directly on the region

Work on lists of matrices indexed by $`\Omega`$, with the sum of the Hilbert–Schmidt inner products. Put $`R_t F(s)=F(s\phi(t))`$. This permutes the list, since right multiplication by $`\phi(t)`$ preserves the j-coordinate and has inverse $`R_{t^{-1}}`$. Substituting the definitions gives $`R_t R_v=R_{tv}`$. Consequently $`A=\sum_t c_t R_t`$ satisfies $`A^2=A`$.

For completeness, the coefficients need not be positive. Centrality makes A commute with each $`R_t`$, hence with $`A^*=\sum_t\bar c_t R_{t^{-1}}`$. Thus $`\|Ax\|^2=\|A^*x\|^2`$ for every list x. Put $`x=F-AF`$. Idempotence gives $`Ax=0`$, hence $`A^*x=0`$, so $`\langle AF,x\rangle=0`$. Pythagoras gives $`\|AF\|^2\le\|F\|^2`$. This proves contraction directly; for a self-adjoint idempotent centrality is unnecessary.

Set $`F(s)=E_s`$ and $`Y=\sum_t c_t E_{\phi(t)}`$. For every h in H the entire sum defining $`AF(h)`$ lies in the region and equals $`B_hY`$ by left covariance. Those $`|H|`$ terms alone have squared mass $`|H|\|Y\|^2`$. Therefore

```math
|H|\|Y\|^2
 =\sum_{h\in H}\|AF(h)\|^2
 \le\sum_{s\in\Omega}\|AF(s)\|^2
 \le\sum_{s\in\Omega}\|F(s)\|^2
 \le |H|u\lambda.
```

Divide by $`|H|`$. This proves (W). It makes no claim that the original error entries are equal across all of $`\Omega`$, or that a small sum of individual squares always controls a weighted sum without hypotheses.

## 6. What has and has not been proved

Given the lower-level results above, neither page 38 error bound is assumed. The two estimates follow, with a common sharper allowable factor. The underlying lattice, orbital, cut-kernel and classification theorems and the actual realization of the amplitude and covariance hypotheses remain external to this derivation. In particular the separate character estimate and global overlap estimate needed for page 31 have not been deduced here. The improvements are specific to this one restricted moment. See the [source register](two-errors-map-20261228.md) for exact locations and tests.
