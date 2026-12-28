# Milestone 15. The all-places fixer bound

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Derivation, 2 December 2026, Toronto.

Choose one member of each of the $`f`$ conjugate pairs above the split prime
$`p_0`$. For each pair select a nonzero Bessel-frame vector in the residue space
at either member. The fixer $`F`$ consists of the residue-group elements
that fix the selected vector in every pair. Write

```math
\beta(s)=\|P^*\rho(s)P\|_{\rm HS}^2,\qquad
 C_f=b^{-6kf}D_{\rm main}.
```

Then

```math
\sum_{s\in F}\beta(s)\le C_f.                 \tag{1}
```

This is the terminal input of Liu's Lemma 26.9(b) and the all-places branch
of Step 16's weighted maximum. The proof uses the identity defect and the
remaining-term estimates from fitted unfolding. [Liu 26.6–26.9][liu-fixer]
· [Step 16][step16] · [Fitted unfolding][fitted] · [Source map][map]

## The weight and the sizes

Use the same finite group $`\bar G`$, unitary action $`\rho`$, and scaled map
$`P=(\operatorname{vol}J\,\nu)^{-1/2}\mathcal P`$ as in Step 16. Write
$`P_s=P^*\rho(s)P`$. Its $`(c,c')`$ block is the entrywise conjugate of
$`A(c,s,c')/\nu`$, where $`A`$ denotes the **full** raw amplitude sum and
$`\nu>0`$ is the common covolume. Thus $`\beta(s)`$ is the sum of the raw
absolute squares at $`s`$ divided by $`\nu^2`$. All weights are nonnegative.

| Quantity | Meaning and use |
| --- | --- |
| $`D_X`$ | Number of source classes times the number of Bessel coordinates per class. It is $`\Vert I\Vert _{\rm HS}^2`$. |
| $`\bar R_0`$, $`D_{\rm id}`$ | Reduction of the integral Bessel subgroup and the identity comparison scale $`D_{\rm id}=\vert \bar R_0\vert D_X`$. The latter is a scale for subgroup mass. |
| $`D_{\rm main}`$ | $`D_X^2/(\deg\operatorname{mass}_r)`$, with positive Bessel degree and definite mass. |
| $`M=p_0p_1`$ | Level product. Each $`p_i`$ has $`f`$ chosen places, each with residue-field cardinality $`p_i`$. |
| Admissible sizes | $`b\ge1000,\ k\ge2000(\varrho+1),\ f\ge1,\ b^{10}\le p_0,\ 2\le M\le b^{23},\ b^{11kf}D_{\rm id}\le D_{\rm main}`$. They imply $`kf\ge40`$ and $`23f+1\le5kf`$. |

Both comparison scales are nonnegative. Every bound below holds even if a
comparison mass is zero. [Definitions][dimensions] · [Admissible sizes][sizes]
· [Moment ratio][ratio] · [Block identity][blocks]

For the uniform pointwise bound, set $`V_a=\rho(a)PP^*\rho(a)^*`$. The
Hilbert–Schmidt Gram identity
$`\langle V_a,V_c\rangle_{\rm HS}=\beta(a^{-1}c)`$ follows from cyclicity
of trace. Since unitary conjugation preserves the Hilbert–Schmidt norm,
Cauchy–Schwarz gives $`\beta(s)\le\beta(1)`$. The identity estimate of
Liu 26.7(c), obtained in Step 26 on the one-prime agreement set, gives
$`\|P^*P-I\|_{\rm HS}\le b^{-6}\sqrt{D_X}`$. The triangle inequality yields

```math
\beta(1)\le(1+b^{-6})^2D_X\le2D_X
```

because $`b^{-6}\le1/4`$ and $`(5/4)^2<2`$. The identity estimate is an
input to this count. Its proof enters before the pointwise count is used.
[Positive type and identity bound][pointwise] · [Step 26 defect][step26]
· [Liu 26.7(c), 26.9(a)][liu-fixer]

## The meeting norm at the chosen pairs

For a place $`v`$ over $`M`$, say that $`s`$ meets at $`v`$ if the reduced
frame span and its transform by $`s`$ share a nonzero vector. The meeting
norm $`\operatorname{mn}(s)`$ is the product of the residue-field
cardinalities at the places where it meets. The plane at $`\bar w`$ uses
the inverse adjoint of the chosen component at $`w`$.

Index the chosen places by $`w`$. A choice is a side
$`\epsilon_w\in\{0,1\}`$ and nonzero frame coordinates $`d_w`$.
The map $`w\mapsto (0,w,\epsilon_w)`$, with $`0`$ indexing $`p_0`$, is
injective because it retains $`w`$. If $`s\in F`$, the vector with
coordinates $`d_w`$ belongs to both spans at that side, using the same
$`d_w`$ as a witness in each. There are $`f`$ distinct factors of $`p_0`$.
Every other factor in the product is at least one. Hence

```math
\operatorname{mn}(s)\ge p_0^f
                 \quad\text{for every }s\in F.                       \tag{2}
```

The one-prime agreement bound in Step 26 uses both sides of its pairs.
Here the choice specifies one side per pair, which suffices for (2).
[Frame and meeting norm][meet] · [All-places injection][meet-injection]

## Partition by the scalar-coset predicate

Let $`U_{\rm sc}`$ consist of $`s\in\bar G`$ for which there are an integral
finite adelic scalar $`\zeta`$ and a **single** $`t\in\bar R_0`$ with
$`s_{i,w}=(\zeta\bmod w)t_{i,w}`$ at every chosen place above both $`p_i`$.
This is the counting predicate in the formal source. It includes every
scalar exception from Liu 26.6(a), whose scalar is integral of norm one.
It also includes all of $`\bar R_0`$, by taking $`\zeta=1`$.
Define $`\Omega=F\setminus U_{\rm sc}`$. Then

| Part of $`F`$ | What it contains | Weight to be bounded |
| --- | --- | --- |
| $`F\cap U_{\rm sc}`$ | Elements admitting the integral scalar expression, including the identity coset | Full $`\beta`$, by a finite cardinality bound |
| $`\Omega`$ | Elements with no such expression | Full $`\beta`$ equals the normalized squared moment of the off-Bessel terms here |

The two parts are disjoint and their union is $`F`$. Over $`\Omega`$,
the rational Bessel contribution $`r_\psi(s)`$ vanishes by its support
in $`\bar R_0`$. The domain also avoids the nonidentity integral norm-one
scalar cosets required by the expansion of squares. These two facts use
the respective hypotheses of the support identity and the expansion.
[Scalar predicate][scalar] · [Support][support] · [Expansion domain][domain]

## Scalar cosets

For each element in $`U_{\rm sc}`$, choose one representation and retain
the vector of scalar residues and $`t`$. Together they determine all chosen
components of $`s`$, hence $`s`$. The chosen components determine the
conjugate components by inverse adjoint. The vector of scalar residues
has at most $`p_0^f p_1^f=M^f`$ possibilities. Counting even the zero
residues only enlarges the bound. Thus
$`\lvert U_{\rm sc}\rvert\le M^f|\bar R_0|`$, and

```math
\sum_{s\in F\cap U_{\rm sc}}\beta(s)\le2M^fD_{\rm id}.
```

The scalar budget is

```math
\begin{aligned}
 8M^fD_{\rm id}
 &\le b^{23f+1}D_{\rm id}
 \le b^{5kf}D_{\rm id}
 \le b^{-6kf}D_{\rm main}=C_f .
 \end{aligned}                                                       \tag{3}
```

The inequalities use $`8\le b`$, $`M\le b^{23}`$,
$`23f+1\le5kf`$, and the lower moment ratio. Dividing (3) by four
gives Liu's $`C_f/4`$ bound for this contribution. The formal terminal
proof uses its relaxation to $`C_f/2`$, which leaves enough room for
$`\Omega`$. [Cardinality and scalar budget][count] · [Formal terminal split][terminal]

## The off-scalar contribution

Set $`z=p_0^f>0`$ in the link estimate, using (2) uniformly across
$`\Omega`$. For the cut Bessel function, square each link sum of terms
of nonzero discriminant and sum over the links, classes and $`s\in\Omega`$.
The resulting raw link second moment is at most $`L\nu^2`$, where

```math
L=\left(\frac{b^{2f}}{p_0^f}\right)^k D_{\rm main}.
```

This is the link estimate of Liu 27.26(c), traced in fitted unfolding.
The factor $`\nu^2`$ is removed when passing from the raw squared
amplitudes to the normalized squares. In particular $`L`$ is the
normalized bound to use inside the square root.

| Input to the expansion | Size before taking any root | Where it is used |
| --- | --- | --- |
| Equal links with nonzero discriminants | Raw $`L\nu^2`$ | Supplies the normalized link term $`\sqrt L`$. |
| Different links or a zero discriminant | Normalized $`b^{-kf}D_{\rm id}`$ after dividing the raw pair contribution by $`\nu^2`$ | Enters the cut moment. Its root is at most $`b^{-20}\sqrt{D_{\rm id}}`$ since $`kf\ge40`$. |
| Full-to-cut difference | Normalized $`b^{-40}D_{\rm id}`$ as a squared bound | Enters the triangle inequality in the root as $`b^{-20}\sqrt{D_{\rm id}}`$. |
| Bessel term $`r_\psi`$ on $`\Omega`$ | Zero by support | Identifies the normalized off-Bessel moment with the full $`\beta`$-mass on $`\Omega`$. |

Liu 26.7(a) yields

```math
\left(\sum_{s\in\Omega}\beta(s)\right)^{1/2}
       \le\sqrt L+ b^{-15}\sqrt{D_{\rm id}}.
```

In this bound the two root errors in the table have already been paid:
$`2b^{-20}\le b^{-15}`$. The remaining-term replacement uses the
vanishing of the blocks that fail agreement and the exclusion of the
level-zero norm-one exception. [Liu 26.7(a)][liu-fixer]
· [Liu 27.26][liu-link] · [Raw links][links] · [Expansion in the root][expansion]

The link budget follows from $`p_0\ge b^{10}`$:

```math
L\le b^{-8kf}D_{\rm main}=b^{-2kf}C_f\le C_f/8.
```

For the other root input, its square is $`E=b^{-30}D_{\rm id}`$.
By $`b\ge1`$, $`M^f\ge1`$, and (3),

```math
E\le D_{\rm id}\le M^fD_{\rm id}\le C_f/8.
```

All quantities in these inequalities are nonnegative. Therefore

```math
\sum_{s\in\Omega}\beta(s)
 \le(\sqrt L+\sqrt E)^2
 \le2(L+E)\le C_f/2 .
```

The inequality uses $`2\sqrt{LE}\le L+E`$, with equality when the two inputs
are equal. Adding the scalar part proves the slightly sharper $`3C_f/4`$
bound with Liu's scalar budget, hence (1). With the formal scalar
relaxation the two $`C_f/2`$ bounds prove (1) directly.
[Link budget][link-budget] · [Root and sum][terminal]

## Worked controls

These finite checks exercise the predicates and normalization independently
of the analytic estimates. [Local controls][checker]

| Part of the proof | Worked control | Changed condition |
| --- | --- | --- |
| Meeting norm | Two pairs over 5, one selection at $`w_1`$ and one at $`\bar w_2`$, contribute $`5\cdot5=25`$. | Dropping the conjugate-side selection gives 5. Requiring both sides gives the unsupported 625. |
| Scalar branch | In a toy partition take the identity coset with weight 2, a second scalar coset with weight 1, and one off-scalar element with weight 1. The two masses are 3 and 1. | Dropping the identity coset from the predicate sends its weight 2 into the domain where $`r_\psi`$ must vanish. |
| Off-scalar branch | With $`\nu=3`$, a raw squared link sum 18 gives $`L=18/9=2`$. With $`C_f=16`$ and $`E=2`$, both squared inputs are $`C_f/8`$. The squared sum of roots is 8. | Division by 3 gives 6 for $`L`$. Omitting the cross term gives 4 for the squared sum and falsely shrinks the bound. |
| Step 16 interface | At a toy weight multiplier $`a=4`$, a terminal choice with two places and mass $`C/16`$ has weighted mass $`C`$. Adding one place in the nonterminal branch gives a mass cap $`T/4`$. | Multiplying the terminal mass by only 4 or keeping the old cap $`T`$ changes the input to the weighted comparison. |

## Step 16 adoption

The weighted maximum in Step 16 uses the same $`\beta`$ throughout and
allows an empty choice, whose fixer is $`\bar G`$. To distinguish the
level product $`M`$ from Step 16's maximum, call the latter $`W`$.

| Maximizing choice | Input already written | Interface to the existing deduction |
| --- | --- | --- |
| All $`f`$ pairs | (1) | Multiplication by $`b^{6kf}`$ gives $`W\le D_{\rm main}`$. |
| Fewer than $`f`$ pairs | The normalized **full** open-fixer estimate and the conditional non-open share | At an unused pair, adjoining either side's nonzero vector adds a single $`b^{6k}`$ factor. Maximality supplies the required stabilizer cap $`b^{-6k}`$ times the current mass. After weighting, the open part is at most $`(1+4b^{-4})D_{\rm main}`$ and the non-open part at most $`b^{-4}W`$. |
| Empty choice comparison | The empty fixer is all of $`\bar G`$ | Its weight multiplier is 1, so its mass is at most $`W`$. |

The recurrence in Step 16 uses this interface to give
$`(1+9b^{-4})D_{\rm main}`$ as its upper bound. The final manuscript
join will match all three fixer inputs, the independently supplied
identity defect and bad-type loss, and the target dimension using the
same source, target, normalization and residue group. This chapter
establishes the terminal estimate from the named
inputs.
[Full open input][open] · [Non-open input][non-open] · [Formal consumer][consumer]
· [Step 16][step16]

[liu-fixer]: https://hexagonmath.org/pdf/2611.01236v1#page=189
[liu-link]: https://hexagonmath.org/pdf/2611.01236v1#page=214
[step16]: b-near-isometry-second-moment.md
[step26]: b-amplitude-identity-defect.md
[fitted]: milestone-15-fitted-unfolding.md
[open]: milestone-15-open-cell-link.md#6-the-full-open-fixer-input-to-step-16
[non-open]: milestone-15-non-open-fixer.md
[map]: milestone-15-terminal-fixer-map.md
[checker]: ../calculations/reading/check_milestone_15_terminal_fixer.py
[dimensions]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L465-L491
[sizes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L82-L145
[ratio]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L507-L520
[blocks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L92-L142
[pointwise]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L524-L580
[meet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L135-L229
[meet-injection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L129-L143
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L278-L282
[support]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L65-L83
[domain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L327-L344
[count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L85-L108
[links]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L759-L826
[expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L549-L592
[link-budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L162-L194
[terminal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L196-L257
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L430-L513
