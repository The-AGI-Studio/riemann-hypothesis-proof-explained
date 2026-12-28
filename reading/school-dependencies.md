# Which calculations still need a proof?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Reading order](school-reader.md) · Technical notes for the teaching draft

## Scope of the earlier AI reading

The AI referee report (earlier editorial record) checks the old [Step 22](milestone-02-abc-comparison.md) and [map](milestone-02-abc-comparison-map.md), not the school chapters. The conclusion is conditional on the same admissible data and named mathematical inputs. The reviewer found all five C18 comparisons valid under those bounds. The prior 23-row assessment (earlier editorial record) used just thirteen chapters. Its twelve partial matches were a record of what that reading contained. They were never twelve counterexamples to a formal theorem.

Below are my author calculations for the old unmatched clauses. References to [the size inventory](milestone-02-size-consumer-inventory-20261201.md) use its original row numbering. Every “given” below must hold on the same data. A calculation marked supplied here still requires independent checking against its use. The original inventory, contents, source chapters and verdicts are unchanged.

## Read the large numbers without computing them

Use the notation of [the construction](milestone-02-field-places-levels.md), which differs in places from the volume lesson. Set $`y=\log x,\ u=\log x_1,\ L=\log b`$. In this appendix $`s`$ is the tower exponent, not a dimension. All claims below concern the eventual range, meaning every sufficiently large integer $`x`$ for fixed initial parameters. In particular, $`y\ge10^{14}C_0`$, $`C_0\ge64`$, $`q_0,d\le C_0`$, $`x^{10^6}\le x_1`$, $`x_1^{10^6}\le b`$, $`L^{100}\le x`$, $`L\ge u^6`$, $`u\ge10^6 y`$, and $`L\ge10^6u`$.

How do we justify “sufficiently large”? For any fixed positive integer $`j`$, the power series for $`e^y`$ at $`y>0`$ gives $`e^y\ge y^{j+1}/(j+1)!`$. Hence $`Cy^j/e^y\le C(j+1)!/y`$ tends to zero for any fixed positive $`C`$. Apply this with a positive multiple of $`y`$ in place of $`y`$ to compare with any positive power of $`x`$. We use only finitely many such requirements at once. The largest threshold serves them all. A constant chosen later as a function of $`x`$ would invalidate this shortcut.

### C01 · The stronger row gap

We are given $`t=5r`$, $`r\ge x^5`$, and $`\Delta=2r^8`$. Substitute for $`t`$:

```math
500(2r+t)^3+t+2=171500r^3+5r+2\le171507r^3.
```

At $`r\ge10`$ we have $`2r^5\ge200000`$. Multiply by $`r^3`$ to finish. The reason that this gap suffices for the row operation is a separate input. [Ranks](milestone-02-field-places-levels.md) · [Shifted weights](milestone-02-shifted-weights.md).

### C02 · Tower and root comparison

Given $`s\le32y`$, $`y\ge6`$, we get $`s+6\le33y`$. Therefore

```math
\log q_2=(s+6)\log(q_0d)\le33yq_0d,
 \qquad q_2\le x^{33q_0d}.
```

We used $`\log v\le v`$ for $`v>0`$. Also $`m\le2\sqrt{x}, r\le3x^5`$. Thus

```math
m(4r+2)\le2\sqrt{x}(12x^5+2)\le28x^{11/2}<x^{11}\le m^{22}=2^s\le5^s.
```

A prime cannot divide both powers because the only prime divisors are 2 and 5. At least one power therefore works for the indicated coprimality and size tests. This comparison does not by itself construct a required root.

### C03 · Keeping the same sparse set

The [construction of one set for all small primes](milestone-02-field-places-levels.md), lines 255–321 and 360, gives $`D_s\le\#T\,W^6`$ and $`W^6<L`$. Use that very $`T`$ to get $`D_s\le\#T L`$. Its stronger feature is that it is chosen before the small prime is specified. A separate set per prime could not justify reusing the count.

From $`l_0\le2592y,\ k\le r\le3x^5,\ t=5r`$ obtain $`kt+1\le46x^{10}`$. Hence

```math
2l_0(kt+1)\le2(2592)(46)yx^{10}=238464yx^{10}<x^{11}\le2^s.
```

The last strict inequality follows from the growth calculation above. The combinatorial existence and signed noncollision conditions belong to the cited construction.

### C04 · Why both weights have the required divisor

The choice of $`b`$ explicitly makes $`b=q_1x_1h`$ for some positive integer $`h`$. The two base weights are $`b`$ and $`a/x_1=xb/x_1=xq_1h`$. Both are multiples of $`q_1`$. This is a direct consequence of the [original choice](milestone-02-field-places-levels.md), lines 23–32. The fact that the first weight divides another quantity would not by itself prove the second divisibility.

### C05 · Scale and order

Since $`y\le u`$, C02 gives $`\log q_2\le33q_0d\,u`$. We have $`q_0d\le y^2\le u^2`$. Thus $`9\cdot33q_0d\,u\le297u^3\le u^6\le L`$ at $`u\ge7`$. Exponentiating gives $`q_2\le b^{1/9}`$.

Further, $`m^{22}=2^s`$ and $`l_0>27s`$ imply $`m^{594}=2^{27s}<2^{l_0}`$. The [marking argument](milestone-02-marking-sizes.md) still needs its short-arc orbit theorem. These inequalities supply only the size conditions.

### C06 · Why splitting was too weak a description

The data specify $`p_i\equiv1\bmod q_2^2`$, so $`p_i-1`$ is divisible by $`q_2^2`$. Reducing to the smaller conductor explains splitting, but discards the extra power. The residue field at the chosen place has $`p_i`$ elements. Its nonzero elements form a cyclic group of order $`p_i-1`$. Send a generator to a complex root of unity of exact order $`q_2^2`$. Raising the image to $`p_i-1`$ gives one, so the assignment respects the group relation. No smaller positive exponent than $`q_2^2`$ kills the resulting character, as evaluation on the generator shows. This uses the cyclicity theorem for finite fields and the chosen-place identification. It explains why the square matters.

[Actual divisibility](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L142-L150) · [Character of exact order](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L131-L144) · [Second use in labels](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels.lean#L358-L375).

### C12 · Loss of good types

Use $`x^{11}\le f\le x^{12}`$, $`r\le3x^5`$, $`b^{10}\le p_i\le b^{11}`$ and C05. Since $`x^{12}\le b^{1/9}`$ from $`b\ge x^{10^{12}}`$, we have

```math
f(1+q_2+2r)\le b^{1/9}(1+b^{1/9}+6b^{1/9})\le8b^{2/9}.
```

Divide by $`p_i\ge b^{10}`$ and add $`b^{-9}`$. The result is at most $`8b^{-9}+b^{-9}=9b^{-9}\le b^{-8}/2`$ for $`b\ge18`$. Independently,

```math
2r(2r\log p_i+1)9L
 \le6x^5(66x^5 L+1)9L\le3618x^{10}L^2
 \le3618x^{10+2/100}\le x^{11}\le f .
```

The penultimate step uses $`x^{98/100}\ge3618`$. The [filling estimates](milestone-02-filling-sizes.md) and [translated moment](milestone-02-translated-moment.md) use the projected result. The analytic estimate turning those numerical conditions into a bound on discarded types is distinct.

### C17 · Four error allowances

From $`\log N\le30mL,\ m^2\le4x,\ a=xb`$ we have

```math
2mfb\log N\le60m^2fbL\le240faL\le8faL^2u ,
```

since $`Lu\ge30`$. Also $`32u(1+u)\le64u^2\le u^6\le L`$ when $`u\ge4`$.

For the separate row slack, $`n_m\le35x^{11/2}`$ gives $`n_mr^{16}\le35\cdot3^{16}x^{85.5}\le x^{87}\le b`$ eventually. Also $`a/x_1\le b`$. The [inventory calculation](milestone-02-size-consumer-inventory-20261201.md), line 85, now gives

```math
m\,25fL(b+a/x_1+n_mr^{16})\le75fmbL\le faL^3/2
```

because $`150m\le300\sqrt{x}\le xL^2`$. Finally $`32faL\le faL^3/2`$ by $`L^2\ge64`$. The row estimate itself, the four local cases and their correct multiplicities still have to be supplied. The [weak lower-chain bound](milestone-02-weak-lower-chain-sizes.md) measures a different error.

### C18 · The comparison

[All five inequalities expanded in Lesson 3](school-21-22.md) · Independent mathematical report (earlier editorial record). The referee passed the old deduction on its named assumptions, including the two copies of the index, the same witnessed family and the use of the nonnegative part before increasing its multiplier. No new verdict on the school text is implied.

### C19 · Class counts

For the ideal classes the [field chapter](milestone-02-field-places-levels.md), lines 230–251, uses a small ideal in each class to get $`\log h_E\le 6x^{24}(\log 2+12\log x)\le x^{30}`$. The last comparison follows by dividing by $`x^{24}`$ and applying the growth calculation. For the unitary classes the [formal use at lines 209–223](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L209-L223) invokes an independent class-count theorem with the principal level contained in the chosen level. Its bound $`H_1\le e^{x^{30}}`$ gives $`\log H_1\le x^{30}`$. This step still imports the class-count theorem.

For the odd-class number allowance, $`q_1\le x^{12}, t\le15x^5\le x^{12}, 3\le x^{12}`$ yield

```math
4(q_1+t+3)^{27}\log2+\log h_E
 \le4\cdot3^{27}x^{324}+x^{30}\le x^{2000}
```

eventually, since the quotient by $`x^{2000}`$ is bounded above by a sum of fixed multiples of negative powers. The Galois-cohomology estimate controlling the original class group is a premise. [Formal use](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L153-L172).

### C21 · The missing allowance at the earlier step

Here $`A_0=fmbL^2`$, so $`A_0\ge b`$. Since $`x\ge2`$ and $`10^{12}-999\ge4`$, we have

```math
A_0\ge b\ge x^{10^{12}}\ge x^{999}2^4\ge12x^{999}.
```

Divide by 2. This yields $`6x^{999}\le A_0/2`$. The [terminal calculation](milestone-02-terminal-denominator-budget.md) still takes the original complex determinant estimate as input.

### C23 · What survives transport?

In the [exchange chapter](c-theta-averaging-identity.md), lines 125–140, let $`q`$ denote the negative-sign count here, not the prime modulus. The required even rank is $`2q+2s_0`$ for $`s_0\ge1`$. For each infinite place use a nonnegative integer determinant count $`d_\tau`$. Then $`\mu_\tau=d_\tau+s_0`$ gives

```math
2q+2\le 2q+2s_0\le 2q+2\mu_\tau .
```

The [formal transfer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L721-L748) uses the inverse character after division by a fixed power, with the same modulus object and inverse residue character. A character and its inverse have the same kernel because $`z^{-1}=1`$ exactly when $`z=1`$. This alone does not prove that the other multiplied character preserves the required local behaviour. The source uses the tame-character hypothesis and the prescribed weight of that power. The support belongs to the unchanged modulus. Its nonempty support and separation from its conjugate must already be proved for the actual input.

The [worked substitution](c23-exchange-application-20261228.md) follows the three actual uses. The following lesson explains the arithmetic and the logic of the common test. The theorem that supplies the test still needs its own proof here.

## How can one test work every time?

Imagine two switches labelled A and B. You can test a switch by seeing whether a lamp lights. Yesterday only A worked. Today only B works. It is true that **each day some switch works**. It is false that **one switch works every day**. Try A. It fails today. Try B. It failed yesterday. That exhausts the choices.

The proof needs the stronger promise. Its different days are called *twists*, ways of changing part of the input. Can we choose the test first and still get a nonzero answer every time? Three calculations prepare the question.

### Keep track of what changes

A character assigns numbers to objects so that multiplying objects multiplies their assigned numbers. At a particular prime we call its local rule trivial if it assigns 1 to every allowed unit there. A unit is something we can multiply by an inverse. The support lists the places where the rule is nontrivial.

Try two local rules. The first can give $`-1`$ at A but always gives $`1`$ at B. The second always gives $`1`$ at A but can give $`-1`$ at B. Pick an input giving $`-1`$ at A. The product there is $`(-1)\times1=-1`$. Repeat at B and obtain $`1\times(-1)=-1`$. Everywhere else $`1\times1=1`$. Both labels survive. If both rules instead give exactly the same signs at A, their product there is always $`1`$, because both $`1^2`$ and $`(-1)^2`$ are $`1`$.

In the proof the two lists are the chosen primes and the extra primes of the twist. No label occurs in both lists or opposite its conjugate, its partner under the field's symmetry. Why can an extra prime not be a chosen prime or its partner? The two whole numbers controlling those lists have greatest common divisor 1. A shared prime below those places would divide both numbers. The separate rule within each list also excludes partners. The fixed list contains at least one prime, even when the extra list is empty. The weight adjustment has local rule 1, so it keeps every label. Taking reciprocals also keeps the list because only 1 has reciprocal 1.

### Do the three sums

Here is a small arithmetic model. The actual theorem needs much larger numbers and extra facts. Use $`M=2,\ k=200,\ j=2`$. These stand for the number of stages, a starting dimension, and our stage. Then $`r=k+M-1=201`$ and $`t=5r=1005`$. Use a sample weight of 1210. A weight is a number that adds when these characters are multiplied and changes sign when we take the inverse.

For each row, add the dimensions a and b. Halve the total and subtract the number q of negative signs. Call the answer s. If the determinant count is D, the weight starts at $`q-D`$. Subtract q to get $`-D`$, subtract s to get $`-D-s`$, and change sign to get $`D+s`$.

1. The first row has $`a=2,b=0,q=0,D=0`$. We get $`s=2/2-0=1`$. The weight goes from 0 to 0 to $`-1`$ to 1.
2. The second has $`a=6,b=2,q=2,D=0`$. We get $`s=8/2-2=2`$. The weight goes from 2 to 0 to $`-2`$ to 2.
3. For the third, compute $`z=(7M+k)/2=(14+200)/2=107`$. Then $`b=3M=6`$, $`a=b+2z=6+214=220`$, and $`q=2`$. So $`s=226/2-2=111`$. The first adjustment is $`e=j+(t+k-1)/2=2+1204/2=604`$. The determinant count is $`D=1210-604=606`$. The weight goes from $`2-606=-604`$ to $`-606`$ to $`-717`$ to 717.

Try the third row another way. The later adjustment is $`u=j+(t-11M-1)/2=2+982/2=493`$. Subtract it directly from the weight and get $`1210-493=717`$. Why must the answers agree? Subtract the two formulas for e and u. The two copies of j cancel. So do the two copies of t and the two copies of $`-1`$. This leaves

```math
e-u=(k+11M)/2=(k+7M)/2+2M=z+2M.
```

But $`s=(a+b)/2-q=(6M+2z)/2-M=2M+z`$. So $`e-u=s`$. Subtracting e and adding s does exactly the same thing as subtracting u. That last argument works for every row of the third kind.

### Which number may we divide by?

If $`c_0^2=9`$ for a real number, zero is impossible because $`0^2=0`$. The actual proof uses the squared size of a complex number and proves that size is nonzero. It can divide by that number. A second number in the numerator may still be zero. For instance $`0/3=0`$. We need a further argument to prove that the later multiplier cannot vanish.

Take a nonzero input y. We need one fact still to be taught. **If all the tests give zero, then y is zero.** Suppose that every test gave zero for our y. The fact would force y to be zero, contradicting our choice. So at least one test gives a nonzero answer. Pick it now, before choosing a twist.

The proof lets us set all other tests to zero. It also proves an equation in which the chosen answer, multiplied by a fixed nonzero number, equals a twist-dependent multiplier times a twist-dependent reading. The left side is now the **same nonzero number every time**. Say the answer is 3 and the fixed number is 2. Then each twist must give a product of 6. One might give $`2\times3`$, another $`3\times2`$. Could any give $`0\times7`$? No. It would say $`6=0`$. This is why the multiplier cannot vanish.

**What remains to explain?** The switches example shows why changing the test after seeing the twist would be a weaker promise. The proof above uses the stronger promise because the equation has a side independent of the twist. We still owe proofs that the nonzero input exists, the tests detect every such input, and the equation holds. Knowing how to use those facts is one step towards the prime estimate.

## What would count as completion?

1. Independently check these new numerical deductions and match each to the actual place where its conclusion is used. Keep C07, C08 and C20 as named field, period and regular-family premises until their proofs are taught.
2. Unpack all imported theorems. For Step 22 this includes B’s near-isometry and translated moment, A’s short integral span and local divisibility, C’s common twists and product formula, compatible data existence and the subsequent argument about zeros. See S22-U1 through U6 and E1 in the earlier report.
3. Prove the separate analytic prerequisites of Steps 01 and 24. A link to Lean or a worked model alone does not teach those proofs.
4. Obtain a separate reading of the new text, test comprehension with real learners under appropriate permission, and record which question first defeats a reader. No such human result is claimed here.
