# How few auxiliary primes can fail?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

**Working research note, 28 December 2026.** This is an alternative deduction inside the [one-sided criterion, Lemma 3](one-sided-zero-criterion.md#3-a-prime-for-which-the-twists-cannot-cancel-a-zero). It supplies [input B in the fixed-modulus reduction](RH-ORIGINAL-REDUCTION-20261228.md). It uses the Alpöge and Claude argument, as explained by [Liu, Theorem 5.6 and Appendix B.6](https://hexagonmath.org/pdf/2611.01236v1#page=20) and [Rubinstein, Theorem 4.1](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=12). The comparison is with the exponent in our previous text. No novelty or priority claim is made.

## Proposition

Fix $`q=18480,\ a=9239,\ 1/2<\beta<1`$ and $`0\le H<\infty`$. Set $`\delta=(\beta-1/2)/9`$. A prime $`d\equiv a\bmod q`$ is bad if for some character $`\chi\bmod q`$ the function $`L(s,\chi(\cdot/d))`$ has a zero with $`\Re s\ge\beta,\ |\Im s|\le H`$. Here the character inside $`L`$ is $`n\mapsto\chi(n)(n/d)`$, with the second factor a Legendre symbol. For $`X\ge2`$ the number of bad primes up to $`X`$ is

```math
\ll_{q,\beta,H} X^{1-2\delta}.
```

The earlier argument gave $`X^{1-\delta/2}`$ in this notation. Two changes suffice. Retain the sum of squares until after restricting to the bad indices, and use the strict margin in the three-lines inequality. The new exponent is still far from an assertion of no exceptions at every height.

## Proof with exact inputs

1. For fixed parity $`j=0,1`$, put $`w_j(t)=t^j e^{-\pi t^2}`$ and $`\theta_c(u)=\sqrt u\sum_{n\ge1}c_n w_j(nu)`$. Write $`J(c,T)`$ for the integral of $`|\theta_c(u)|+|\theta_{\mu c}(u)|`$ against $`du/u`$ from $`1/T`$ to infinity. The sequence $`\mu c`$ is the pointwise product with the Möbius function. We use two estimates proved in the earlier [Lemma 3](one-sided-zero-criterion.md), lines 99–142. For clarity their precise scope follows.

   * For a primitive nonprincipal character $`\eta`$ of conductor $`k\le T^2`$, choose $`j`$ by $`\eta(-1)=(-1)^j`$. Write $`\gamma_j(s)=\tfrac12\pi^{-(s+j)/2}\Gamma((s+j)/2)`$ and $`M_T(s)=\int_{1/T}^\infty\theta_{\mu\eta}(u)u^{s-1/2}\,du/u`$. The function $`P_T=\gamma_j L(\cdot,\eta)M_T-\gamma_j^2`$ is bounded and holomorphic on the strip $`1/2\le\Re s\le2`$ for each such $`\eta,T`$. On the left it is bounded in modulus by $`2J(\eta,T)^2+C`$, on the right by $`C/T`$, uniformly in $`k`$ and height. Indeed Poisson summation reflects the first theta integral about $`1/\sqrt{k}\ge1/T`$. On the right the reciprocal series is absolutely convergent. Its omitted integral has integrand in absolute value at most $`C u^{-1/2}u^{3/2}/u=C`$, integrated over length $`1/T`$.
   * For any fixed $`|b_n|\le1`$, let $`n_o`$ be the odd part of $`n`$ and $`c_v(n)=b_n(-v/n_o)`$, a Jacobi symbol times $`b_n`$. For $`T\ge1,\ u\ge1/T`$,


```math
\sum_{1\le v\le T^2}|\theta_{c_v}(u)|^2\le C_\delta T^2u^{-2\delta}.
```

     This is the bound **before** the last Cauchy–Schwarz step of Lemma 3. Square odd parts of $`nm`$ give the convergent majorant $`C_\delta T^2u^{-2\delta}\sum_{A,B,C\ge1}(ABC)^{-1-2\delta}`$ by writing $`en=AB^2,\ m=AC^2`$ for $`e=1`$ or $`2`$ and $`A`$ squarefree. For nonsquare odd parts the nonprincipal Jacobi character admits the Pólya–Vinogradov bound, including imprimitive characters. The majorant then is $`C_\delta u^{-2-2\delta}\sum_{n,m\ge1}(nm)^{-1-\delta/2}`$. Use $`u^{-2}\le T^2`$. The same estimate applies with $`b_n`$ replaced by $`\mu(n)b_n`$.

2. Suppose $`J(\eta,T)\le T^{3\delta}`$. The left boundary is now $`O(T^{6\delta})`$. For $`\sigma=\Re s\ge\beta`$ in the strip, the right edge has weight $`w=(\sigma-1/2)/(3/2)\ge6\delta`$. Hadamard's three-lines theorem therefore bounds $`|P_T(s)|`$ by a constant times $`T`$ raised to


```math
6\delta(1-w)-w \le 6\delta(1-6\delta)-6\delta=-36\delta^2<0 .
```

   At a zero of $`L`$, however, $`|P_T(s)|=|\gamma_j(s)|^2`$. Euler products exclude $`\sigma>1`$. The remaining rectangle $`1/2\le\sigma\le1,\ |\Im s|\le H`$ is compact. Both continuous nonvanishing gamma factors there have a common positive lower bound. This contradicts the last estimate once $`T\ge T_0(\delta,H)`$, independent of the conductor. Hence each zero in the tested rectangle forces $`J(\eta,T)>T^{3\delta}`$. The strict term $`-36\delta^2`$ matters. Rounding it up to zero loses this argument.

3. Fix one character modulo $`q`$, with primitive inducing character $`\psi`$ of conductor $`M\mid q`$. Take $`T=\sqrt{qX}`$. Since $`\gcd(a,q)=1`$, a tested prime $`d`$ is coprime to $`M`$. Its twist of $`\psi`$ is primitive of conductor $`Md\le T^2`$, and nonprincipal. The omitted Euler factors for the imprimitive version cannot vanish for $`\Re s>0`$ since $`|\eta(p)p^{-s}|<1`$. All these twists have the same parity because $`d\equiv7\bmod8`$. Quadratic reciprocity gives $`(n/d)=(-d/n_o)`$ on odd parts, including the case of a common factor, and $`(2/d)=1`$. Thus $`b_n=\psi(n)`$ in step 1 represents each twist at index $`v=d`$.

4. Let $`D`$ be the set of bad primes up to $`X`$ **for that character**, and $`N=|D|`$. For $`N=0`$ the bound is immediate. Otherwise apply Cauchy–Schwarz at each $`u`$ to these $`N`$ terms alone, and then enlarge the nonnegative square sum to all indices. For either sequence in the definition of $`J`$ this gives


```math
\sum_{d\in D}|\theta_{c_d}(u)|\le
     \sqrt N\Big(\sum_{1\le v\le T^2}|\theta_{c_v}(u)|^2\Big)^{1/2}
     \le C_\delta\sqrt N\,T u^{-\delta}.
```

   Integrating the two estimates costs $`\int_{1/T}^\infty u^{-\delta}\,du/u=T^\delta/\delta`$. For sufficiently large $`T`$ we have


```math
N T^{3\delta}<\sum_{d\in D} J(c_d,T)\le C'_\delta\sqrt N\, T^{1+\delta}.
```

   Divide by $`\sqrt N T^{3\delta}`$ and square. This yields $`N\le (C'_\delta)^2T^{2-4\delta}=(C'_\delta)^2(qX)^{1-2\delta}`$. Increase the constant for bounded $`X`$. Summing over the 3,840 characters bounds the union, even if some primes are counted more than once.

5. In the block $`[2^m,2^{m+1})`$ each reciprocal is at most $`2^{-m}`$. Multiplying by our count bounds the bad-prime reciprocal sum in that block by $`O(2^{-2m\delta})`$. This is a convergent geometric series over $`m`$. In contrast the reciprocal sum for all primes in this invertible progression diverges by the Euler-product and character argument at Lemma 3, lines 149–152. Therefore infinitely many primes in the class avoid **all** the tested zeros. This proves B. The conclusion holds after fixing the rectangle. No one prime for all heights follows. $`\square`$

## The counting step for a school reader

Suppose ten competitors each have a score greater than 3. The sum of their scores is greater than 30. Their squared scores alone cost more than $`10\times9=90`$. If the entire group has a budget of 81 squared points, ten such competitors are impossible. There can be at most eight, since nine scores strictly above 3 would also cost more than 81. Equality matters. Nine scores **equal to** 3 would fit.

Here each failed test forces a big score. We add up just those failures. The inequality that allows this is $`(x_1+\cdots+x_N)^2\le N(x_1^2+\cdots+x_N^2)`$. Subtract the left from the right and the answer is $`\sum_{i<j}(x_i-x_j)^2`$, which cannot be negative. The proof applies it before integrating because our squared budget is known at each value of $`u`$. Counting everyone first replaces $`\sqrt N`$ by approximately $`T`$ and loses information.

For $`\beta=3/4`$, $`\delta=1/36`$. The old exponent is $`71/72`$. The new one is $`17/18`$. This predicts no specific numerical cutoff without the constants. Merely saying the exceptions form a vanishing fraction of the integers would be insufficient. Even all the primes together form such a fraction.

**Scope.** The score estimate, complex analysis, arithmetic of characters and prime divergence still require instruction for a school reader. The argument uses no assumption of RH. It gives no proof of the arithmetic estimate A. The mathematics author must keep A separate and check the theta transfer at C23 next.
