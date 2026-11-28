# 7. How the two bounds force the prime-counting estimate

[Chaptered explanation](../white-paper.md) · [Previous chapter](06-determinant-lower-bound.md) · [Next chapter](08-ruling-out-off-line-zeros.md)

### What the proof states

This chapter combines Theorems A, B and C. Their proofs use the formal results cited in Chapters 4–6. For admissible data, the weighted combination $`R`$ of prime remainders satisfies $`mR\le fa\log^5 b`$. The proof then obtains an upper bound on the single prime remainder $`R_{d,q_0}(x)`$ at the desired cutoff. [New.star_inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L156) · [New.Data.sum_aPlaces_primeSum and New.Data.totalRemainder_eq](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L110-L182) · [New.Data.primeRemainder_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L27-L67)

### Why it works

**Try the comparison with small numbers.** Suppose the lower bound is $`28`$ and the upper bound is $`37-6R`$. Both must hold for the same quantity. Thus $`28\le37-6R`$, so $`6R\le9`$ and $`R\le1.5`$. At $`R=2`$ the upper bound would be $`37-12=25`$, below the required $`28`$. The actual comparison follows this pattern after including the index and the number of available vectors. [New.star_inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L156)

![A falling line for 37 minus 6R crosses the horizontal line at height 28 when R is 1.5.](../figures/comparing-bounds.png)

*Figure 7. The shaded region shows where the two inequalities can hold in this example. The numbers illustrate the comparison for fixed allowances.*

Choose the translates from Theorem B and apply them to the short spanning inputs from Theorem A. The combined image is unchanged by restricting to those inputs, because they span the source. Select an independent family of $`n`$ translated forms that spans that image. Each member has squared length at most $`e^{A-mR+L}`$ after lifting. Bounding the Gram determinant by the product of the squared lengths permits $`c=n(A-mR+L)`$. Write $`E`$ for the error unit in Theorem A and $`d_{\mathrm{source}}`$ for the dimension of the ramified source. Each translate costs at most $`2E d_{\mathrm{source}}`$ in the allowance for denominators. Theorem B bounds the number $`|T|`$ of translates by $`|T|d_{\mathrm{source}}\le5D\log(1+2b^2)`$. Multiplication gives $`\delta\le10D E\log(1+2b^2)=DI`$, with $`I=10E\log(1+2b^2)`$. Theorem B also gives $`n\ge(1-4/b^2)D`$, exactly the threshold required by Theorem C. Apply C to this family with the allowances $`c`$ and $`DI`$. [New.Data.indexLe_normalizedPoincare and New.Data.enough_forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L373-L453) · [New.star_inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L147) This gives
```math
D(A-3L)\le n(A+L)-nmR+2DI.
```
Since $`n\le D`$ and $`A+L\ge0`$, the right side is at most $`D(A+L)-nmR+2DI`$. Subtract $`DA`$ from both sides, and rearrange:
```math
nmR\le D(4L+2I).
```
The data ensure $`n\ge D/2>0`$ and $`2(4L+2I)\le fa\log^5 b`$. Divide by $`n`$ and use $`D/n\le2`$. This proves $`mR\le fa\log^5 b`$. [New.Data.normSqAt_normalizedPoincare and New.Data.span_short_integralRamified_eq_top](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L227-L286) · [New.Data.exists_le_finrank_iSup_range_normalizedPoincare and New.Data.enough_forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L383-L453) · [New.Data.normalizedPoincare_mem_integralVectors and New.Data.indexLe_normalizedPoincare](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L298-L379) · [New.Data.integral_forms_long](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L248) · [New.star_inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L156)

Each of the $`f`$ infinite places has a remainder-class label modulo $`q_0`$. Let $`N_a`$ count the places of class $`1`$, and let $`N_b`$ count the chosen places of class $`-1`$ that receive the near cutoff. Fix an integer $`n`$ and run through the class-$`1`$ places $`\tau`$ in the count. The weight is read at the place labelled by $`-n\tau`$. When $`n`$ has remainder $`1`$, multiplication by the label for $`-n`$ sends the class-$`1`$ places bijectively onto the class-$`(-1)`$ places. Exactly $`N_b`$ of those places receive the near cutoff. For every other remainder, no place in this sum is sent to a selected place. Start with the far cutoff at every place. Add the near-minus-far contribution at the selected places. After subtracting the main terms the exact identity is
```math
R=a[N_b(R_{d,q_0}(x)-R_{d,q_0}(x_1))+N_aR_{d,1}(x_1)].
```
Solving gives
```math
R_{d,q_0}(x)=R/(aN_b)+R_{d,q_0}(x_1)-(N_a/N_b)R_{d,1}(x_1).
```
The counting identity $`f=\varphi(q_0)N_a`$ and the bound $`N_a/N_b\le\log b`$ make the first term at most $`\varphi(q_0)(\log b)^6/m`$. The last two terms are bounded from above by their absolute values, with factor $`\log b`$ on the last one. [New.Data.sum_aPlaces_primeSum and New.Data.totalRemainder_eq](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L110-L182) · [New.Data.primeRemainder_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L27-L67)

Fix $`0<\eta<1/100`$. The data for large integer $`x`$ satisfy $`m\ge\sqrt x`$, $`\log b\le2x^\eta`$ and $`\log x_1\ge x^{\eta/12}`$. Thus $`(\log b)^6/m\le64x^{-1/2+6\eta}`$. The known prime number theorem for each fixed modulus bounds the absolute far remainders by $`(\log x_1)^{-B}`$ for any fixed integer $`B`$ at large enough cutoffs. Taking $`B\ge24/\eta`$ gives at most $`x^{-2}`$. The resulting integer bound is $`(64\varphi(q_0)+3)x^{-1/2+6\eta}`$. For large real $`y`$ the passage from $`\lfloor y\rfloor`$ to $`y`$ adds at most $`26/y`$ to the upper bound. Write $`t=-1/2+6\eta`$, so $`-1\le t\le0`$. For $`y\ge2`$ we have $`\lfloor y\rfloor\ge y/2`$. Raising both sides to $`t`$ reverses the inequality and gives $`\lfloor y\rfloor^t\le(y/2)^t=2^{-t}y^t\le2y^t`$. Also $`26/y\le26y^t`$. If $`C=64\varphi(q_0)+3`$, the real-cutoff bound is then $`(2C+26)y^t`$. For large enough $`y`$, $`y^\eta`$ exceeds $`2C+26`$. Choosing $`7\eta\le\varepsilon`$ proves $`R_{d,q_0}(y)\le y^{-1/2+\varepsilon}`$. [New.eventually_exists_data_scales and New.eventually_primeRemainder_natCast_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L69-L155) · [New.eventually_abs_primeRemainder_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L212-L228) · [New.eventually_primeRemainder_le_rpow](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L235)

### Not yet understood

This section lists steps for which the explanation relies on cited results.

Rubinstein's working account uses bounds across words. The connection of all its intermediate quantities to these readable proof objects remains open. [Working-guide comparison](../GAPS.md#chapter-7)
