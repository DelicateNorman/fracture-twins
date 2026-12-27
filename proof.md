# Reproducibility of brittle failure under small threshold perturbations

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. A pair of nearly identical bundles

In a one-dimensional bundle with local load sharing, a run of broken fibers raises the loads on its two neighbors. Once the run is long enough it grows without stopping. The load at which a large sample fails depends on rare weak regions, not just the average strength.

Suppose the individual strengths are known only up to small errors. Two samples agree in their marginal strength law, site by site, and even the **maximum change** of a threshold is small. Will they withstand the same test? We ask for a particular joint survival law at the sample size where breakdown is neither certain nor negligible.

We use the static two-sided rule of Kloster, Hansen and Hemmer [1]. We give a precise size normalization based on the probability of breaking a short segment. The results offered here for review include:

- a recurrence for that probability and its asymptotic expansion through the power prefactor;
- the limiting survival probability for a single ring, and for the two rings obtained by taking the weaker or stronger threshold at every site;
- upper and lower bounds on joint survival and a criterion for the lower bound to be sharp. It concerns how often two different fibers can each trigger the same local failure.

The two-copy question remains open in this note. The stronger-threshold ring gives a natural guess, but even tiny examples show why its prediction is not a finite-sample identity.

\newpage

## 2. Loads, damage and critical size

Use natural logarithms. Take an integer $m\ge4$ tending to infinity. The total force on a ring of $N$ fibers is $2N/m$. Start with every fiber intact. While at least two remain, a survivor with $i,j$ consecutive failed sites immediately to its left and right bears load
$$
                            (2+i+j)/m.
$$
If one remains it bears $2N/m$. Remove all fibers whose threshold is at most their load, repeating until none qualify. Survival means at least one fiber remains. The load is nondecreasing at each surviving site. Hence one can equivalently remove eligible sites one at a time in any order: every deletion in one schedule must have occurred by the end of any terminal schedule, by induction.

A test interval has a permanent intact anchor just beyond each end, with the same load rule at every ordinary site. Failure means all ordinary sites break. Let $w_m$ be the probability that an interval of $m-3$ sites fails with independent uniform $[0,1]$ thresholds. Set
$$
             r_m=w_m/\sqrt m,\qquad N_m=\lfloor 1/r_m\rfloor .         \tag{1}
$$
This defines the size with a short test alone. Equivalently
$$
 w_m=\frac{s_{m-3}}{m^{m-3}},\qquad s_0=1,\quad
 s_n=2n s_{n-1}-\frac12
       \sum_{i+j=n-2}(i-j)^2s_i s_j,\quad n\ge1 ,                   \tag{2}
$$
where all convolution indices are nonnegative; see §6.

The size grows as a positive constant times $m^{-3/4}\exp(m-2\sqrt m)$. In particular the nominal force per fiber is asymptotic to $2/\log N_m$, consistent with [1, §III C]. The correction in the exponent matters at the scale of nontrivial failure probabilities.

\newpage

## 3. Proposed question

Use rings of size $N_m$ from (1). Let $U_i$ be independent uniforms on $[0,1]$ and $\xi_i$ independent fair signs, independent also of all the $U_i$. The two rings have thresholds
$$
             U_i,\qquad V_i=R\left(U_i+
                        \frac{2c}{m\log m}\xi_i\right),
$$
respectively, with fixed real $c>0$. Here $R$ folds the line into $[0,1]$ by reflection: $R(x)=\operatorname{dist}(x,2\mathbb Z)$. Each ring separately has independent uniform thresholds. For example one can represent $U$ by folding a uniform point on a circle of length two: a fixed shift on that circle induces precisely the random signed shift followed by folding.

Let $J_m(c)$ be the probability that **both rings survive** the prescribed loading. Is it true that for every fixed $c>0$,
$$
                   \lim_{m\to\infty} J_m(c)
                       =\exp\{-2+\exp(-c)\}\ ?                      \tag{3}
$$
A negative answer can establish a violation or failure of convergence at one fixed $c$. The thresholds are drawn once per pair. There is no additional thermal noise or randomness in the failure dynamics.

The proposed law interpolates between identical samples at $c=0$ and a product of marginal limits as $c\to\infty$ after taking the size limit. It predicts that, at the scale (1), the rate of local triggers shared by the two copies is the rate of triggers in a single auxiliary sample with thresholds $\max(U_i,V_i)$. It is not clear that every shared trigger requires a common viable order of failures. Distinct orders are exactly the potential source of an excess.

\newpage

## 4. Results for review

**Single-ring normalization.** We show that each ring survives with probability tending to $e^{-1}$. The auxiliary rings with the pointwise minimum and maximum thresholds have limiting survival probabilities
$$
               \exp(-e^c),\qquad \exp(-e^{-c}),
$$
respectively. These are marginal statements. They account for the entire local cascade, allowing mergers of broken intervals.

**Two-ring bounds.** For each $c>0$,
$$
 \exp(-2+e^{-c})\ \le\ \liminf J_m(c)
       \ \le\ \limsup J_m(c)\
       \le\ \exp\left(-2+\frac{2+e^{-3c}}3\right).                    \tag{4}
$$
Consequently the limiting lower and upper bounds have the same first-order change $-c/e$ from $1/e$ at small $c$. Moreover if $c$ is replaced by any nonnegative $c_m\to0$, then $J_m(c_m)\to e^{-1}$. A fixed positive $c$ already causes some loss of agreement, uniformly in the large-size limit.

**Reduction.** We express (3) as concentration of a nonnegative random variable obtained by expanding a single finite-interval failure indicator in a basis on threshold ranks. Its mean tends to one and its second moment is at most $3+o(1)$. For any one fixed $c>0$, (3) is equivalent to that second moment tending to one. In §21 we give an equivalent test involving two candidate trigger sites, with no spectral terminology.

The estimates in §§5–13 establish the normalization and justify passing from a ring to independent intervals, including the errors at the cuts. Sections 14–21 treat dependence between the two samples. All asymptotics refer to integer $m$.

\newpage

## 5. Rank laws and the final gaps

It suffices to know the rank $k=\lceil m U\rceil$ in $\{1,\ldots,m\}$ (zero can be assigned rank one). Besides the uniform law use a parameter $|a|\le1/4$. The masses at ranks $1,m$ are $(1+a)/m,(1-a)/m$ respectively, and the others are $1/m$. Thus the probability of breaking at load $k/m$ is $(k+a)/m$ for $1\le k<m$, and one for $k\ge m$.

Let $p_n(a)$ be the full failure probability of the anchored interval of length $n$, taking $p_0=1$. Use $g=m-3$. For $n\le g+1=m-2$,
$$
                    p_n(a)=s_n(a)m^{-n}.
$$
Here $s_n(a)$ is independent of $m$: any site in a fully failed interval had rank at most $n+1$ when removed, and these rank weights are independent of $m$ after multiplication by $m$. Thus by taking $m$ sufficiently large we define the sequence at every $n$.

A configuration of final survivors partitions the interval into consecutive failed gaps of lengths $i_0,\ldots,i_b$, where $b$ is the number of survivors. Its probability is
$$
         \prod_{\ell=0}^b p_{i_\ell}(a)
             \prod_{\ell=1}^b K^+_{i_{\ell-1},i_\ell},
 \qquad
 K^+_{ij}=\begin{cases}
   1-(2+a+i+j)/m & i+j\le g,\\
   0 & i+j>g .
 \end{cases}                                                       \tag{5}
$$
Indeed the gaps must fail internally with their endpoints held fixed. Conversely they can then all be deleted, and the specified survivors must withstand their final loads, which are their largest. These conditions involve disjoint sets of independent ranks. Empty gaps are permitted. If $b>0$ every gap is at most $g$, since a gap of $m-2$ sites forces further growth.

\newpage

## 6. A two-dimensional transfer calculation

First remove the cutoff algebraically: use the signed kernel
$$
                    K_{ij}=1-(2+a+i+j)/m
$$
with gap weights $w_j=s_j(a)m^{-j}$. The following identities hold as formal series, with all gap lengths allowed or with an arbitrary finite truncation. Put $S(z)=\sum_j w_j z^j$ over allowed gaps and $D=z\,d/dz$. Let $A$ sum weights of all finite lists of at least one gap, inserting $zK_{ij}$ between consecutive gaps to count their intervening survivor. Let $B$ weight each list also by its last gap length. Then, with $h=1-(2+a)/m$,
$$
 \begin{aligned}
 A&=S+z(hS-DS/m)A-(z/m)SB,\\
 B&=DS+z(hDS-D^2S/m)A-(z/m)(DS)B.
 \end{aligned}
$$
This follows by adjoining the last gap. Solving gives
$$
 \begin{aligned}
  A&=S/\Delta,\\
  \Delta&=1-zh S+(2z/m)DS
            + (z/m)^2\big[(DS)^2-SD^2S\big].
 \end{aligned}\tag{6}
$$

For unrestricted lengths the coefficients of $A$ up through $g+1$ are all one by (5): no intervening survivor in those degrees encounters the cutoff. Thus $\Delta=(1-z)S$ through those degrees. Comparing coefficients and taking $m$ arbitrarily large gives
$$
 s_n(a)=(2n+a)s_{n-1}(a)
             -\frac12\sum_{i+j=n-2}(i-j)^2s_i(a)s_j(a),              \tag{7}
$$
where $s_0(a)=1$. At $a=0$ this is (2). We will use the signed calculation again at longer lengths, **bounding** the error of the removed cutoff. It cannot just be ignored.

\newpage

## 7. Asymptotics of the short-segment counts

Set $q_n=s_n(a)/n!$ and $v_n=q_n/q_{n-1}$. Uniformly on $|a|\le1/4$,
$$
                1+\frac{1+a}{n}\le v_n\le 2+\frac{a}{n}.
$$
For the lower bound take a segment of $n-1$ that fails internally, then break the last added site at load $(n+1)/m$, choosing $m>n+1$. The upper bound follows from (7). In particular $q_n$ increases and $q_j\le (9/4)^j$.

Pair equal contributions from interchanged indices in (7). The smaller indices zero and one give, for large $n$,
$$
 v_n=2+\frac a n-\frac{(n-2)^2}{n(n-1)v_{n-1}}
       -\frac{(2+a)(n-4)^2}{n(n-1)(n-2)v_{n-1}v_{n-2}}
       +O(n^{-2}).                                                  \tag{8}
$$
To bound the rest, after division by $n! q_{n-1}$, the terms with smaller index $j\ge2$ are bounded by a constant times
$$
               \frac{(9/4)^j}{\binom{n-2}{j}},\qquad
                          2\le j\le(n-2)/2.
$$
The first such term is $O(n^{-2})$. Beginning at three the consecutive ratios increase, so the maximum is at an endpoint. At three it is $O(n^{-3})$, and at the middle it is exponentially small by the central binomial estimate. Summing gives the stated uniform error.

The two leading terms in (8) at the limit would give $v=2-1/v$, with double root one. The order $1/n$ perturbations of that equation therefore matter even for identifying the first correction.

\newpage

## 8. Controlling the double root

Insert $u_n=1+n^{-1/2}+b/n$ into the right side of (8), excluding its remainder, and subtract $u_n$. The result is
$$
             (2a+5/2-2b)n^{-3/2}+O(n^{-2}).
$$
Indeed with $t=n^{-1/2}$ one uses
$1/u_{n-j}=1-t+(1-b)t^2+(2b-1-j/2)t^3+O(t^4)$ for $j=1,2$.
Choose $b=5/4+a$.

The error $e_n=|v_n-u_n|$ obeys, for some fixed $\eta>0$ and all sufficiently large $n$,
$$
         e_n\le (1-\eta/\sqrt n)\max(e_{n-1},e_{n-2})+C/n^2 .
$$
In the first reciprocal difference the coefficient is
$(n-2)^2/(n(n-1)v_{n-1}u_{n-1})\le1-1/(2\sqrt n)$
for large $n$ since $v_{n-1}\ge1$. The second term contributes $O(1/n)$ to the Lipschitz bound. Induction now gives $e_n=O(n^{-3/2})$: use a sufficiently large multiple of $n^{-3/2}$ as majorant, since $(n/(n-2))^{3/2}=1+O(1/n)$.

Taking logarithms yields
$$
        \log v_n=n^{-1/2}+(3/4+a)/n+O(n^{-3/2}).
$$
Subtract $2(\sqrt n-\sqrt{n-1})+(3/4+a)\log(n/(n-1))$ for $n\ge2$. The remainder is uniformly summable with tail $O(n^{-1/2})$. Hence for a positive continuous function $C(a)$,
$$
       s_n(a)=C(a)n!\,e^{2\sqrt n}n^{3/4+a}(1+O(n^{-1/2})).           \tag{9}
$$
Continuity follows by uniform convergence of the logarithmic correction and positivity of all finite counts. This also specifies the constant by an ordinary limit.

\newpage

## 9. Which long gaps can contribute?

Return to $g=m-3$, $w_i=s_i(a)m^{-i}$. In §§9–12 write
$$
             r(a)=w_g/\sqrt m,\qquad r(0)=r_m.
$$
Stirling's formula in (9) gives, uniformly for $|a|\le1/4$,
$$
   r(a)=\sqrt{2\pi}\,C(a)m^{3/4+a}e^{-m+2\sqrt m}
                                (1+O(m^{-1/2})).                   \tag{10}
$$
Here $(g/m)^g e^{m-g}\to1$ with relative error $O(1/m)$. In particular for fixed real $t$, $r(t/\log m)/r_m\to e^t$.

We need two bounds on the truncated list:
$$
   \sum_{i=1}^g w_i=O(1/m),\qquad
   \sum_{\substack{0\le i,j\le g\\ i+j\ge g+1}} w_i w_j
                       =O(w_g/m).                                 \tag{11}
$$
For $1\le i\le g/2$, Stirling and (9) give
$w_i\le C i^{5/2}e^{2\sqrt i}(i/(em))^i$.
In particular $\sum_{1\le i\le g/2} i\,3^i w_i=O(1/m)$ by extracting one factor $i/m$ and summing with ratio base $3/(2e)<1$. For $g/2\le i\le g$, $w_i\le e^{-0.8m}$ for sufficiently large $m$, since $u(\log u-1)$ decreases on $[1/2,1]$ and has value below $-0.84$ at $1/2$. This proves the first bound and handles pairs with both indices large in the second.

For the rest take $i\le g/2$ and $j=g-d$ where $0\le d<i$. Then $w_{g-d}/w_g\le m^d(g-d)!/g!\le3^d$ by the monotonicity in §7. Summing proves (11), also counting the opposite order.

\newpage

## 10. What is left after cancellation?

In (6) now truncate $S$ at $g$. Write
$$
                 R=\Delta-(1-z)S,\qquad H=R/S,
              \qquad A=\frac1{1-z+H}.
$$
Here $R$ denotes a polynomial, not the folding map. For a series $F=\sum f_i z^i$ write $\|F\|=\sum|f_i|$.

By (7) the coefficients of $R$ through degree $g$ vanish. At $g+1$ the coefficient is $w_{g+1}$, since only the negative term $-w_{g+1}$ in the full identity is missing. Above that degree only the quadratic convolution term remains. At $g+2$ its two extreme entries give $-g^2 w_g/m^2$. The remaining terms over all degrees have total norm $O(w_g/m)$ by (11), including the interior terms with $i+j=g$ (the same proof with $d=i$). Hence
$$
 R=z^{g+1} w_{g+1}-z^{g+2}\frac{g^2}{m^2}w_g+R_*,
             \qquad \|R_*\|=O(w_g/m).
$$
The ratio $w_{g+1}/w_g=(g+1)v_{g+1}/m$ is $1+m^{-1/2}+O(m^{-1})$ by §8. The cancellation of the order-one pieces leaves
$$
       R(1)=r(a)(1+O(m^{-1/2})).
$$

Since $\|S-1\|=O(1/m)$, the geometric series gives $\|1/S-1\|=O(1/m)$. In particular $H$ has the same two-term expansion above with a remainder of the same norm order. The two **separate** large coefficients need to be retained in evaluating the effect of $H$ on a finite interval.

\newpage

## 11. Coefficients at intermediate lengths

For $2m\le l\le m^2$, the signed list sum satisfies
$$
                 1-[z^l]A=(l-g) r(a)(1+O(m^{-1/2})).                \tag{12}
$$
Indeed expand $A=(1-z)^{-1}\sum_{j\ge0}(-H/(1-z))^j$. The linear deficit is
$$
 \begin{aligned}
 [z^l]\frac{H}{(1-z)^2}
  &=(l-g)w_{g+1}-(l-g-1)\frac{g^2}{m^2}w_g
                     +O(l w_g/m)\\
  &=(l-g)r(a)(1+O(m^{-1/2})).
 \end{aligned}
$$
The extra copy of $g^2 w_g/m^2$ is within the error since $l\ge2m$. For higher terms use
$$
       |[z^l]H^j/(1-z)^{j+1}|
               \le\|H\|^j\binom{l+j}{j}
               \le ((l+1)\|H\|)^j.
$$
Their sum is $O(l^2 w_g^2)$, negligible by (10). This proves (12).

We still need to compare with the true nonnegative list sum $A^+$ over gaps at most $g$ with $K^+$ from (5). For degrees $l>g$, its coefficient is **exactly** $1-p_l(a)$: the single gap for a fully failed interval is absent, and all lists with survivors are included when possible. At smaller degrees the coefficient equals one. In particular coefficients are always bounded by one. This fact lets us estimate the effect of forbidden transitions without summing absolute weights of long signed chains.

\newpage

## 12. Restoring the physical cutoff

In a signed list expand each $K$ as $K^++B$ with $B=K-K^+$. Call a maximal run of consecutive $B$ edges a run. The unsigned weight of a run includes all its gap vertices and the intervening factors $|B_{ij}|$; the extra powers of $z$ record total length, including one site for each edge.

Since $B$ is supported on $i+j\ge g+1$ and $|B|\le 2$, (11) bounds the total one-edge run weight by $O(w_g/m)$. Every continuation costs at most
$$
            \max_{0\le i\le g}\sum_{j=0}^g |B_{ij}|w_j=O(1/m),
$$
because it requires $j\ge1$. Hence the nonnegative run series $Z$ counting any nonempty run has $\|Z\|=O(w_g/m)$.

Before, between and after runs, delete positive-kernel edges touching the runs, retaining their length-one factors $z$ and bounding their weights by one. What is left in each intervening portion is either empty, a single connecting edge between two runs, or a nonempty list counted by $A^+$ with one attaching edge at an end of the full chain, two in the interior. Thus each of the $b+1$ portions for $b$ runs is bounded coefficientwise by $4/(1-z)$. The coefficient of degree $l$ in the absolute correction is at most
$$
         \sum_{b\ge1} 4^{b+1}\binom{l+b}{b}\|Z\|^b
                           =O(l w_g/m)
$$
through our range of lengths. The bound works for either sign of $a$, even on the first forbidden diagonal. Combining with (12) proves
$$
         p_l(a)=(l-g)r(a)(1+O(m^{-1/2})),\qquad
                        2m\le l\le m^2 .                            \tag{13}
$$
This estimate is for the probability of **complete failure** between fixed anchors, not the probability of a specified avalanche history.

\newpage

## 13. From anchored intervals to the ring

Put $h=\log m$, $L=\lceil m\sqrt h\rceil$ and $b=\lfloor N_m/L\rfloor$. Use $b$ disjoint intervals of length $L$ with a remainder of length less than $L$. The anchor test uses just the ordinary thresholds in each interval. For fixed $t$ and $a=t/h$, write $p=p_L(0)$. Equations (1), (10) and (13) give
$$
             p\to0,\quad bp\to1,\qquad p_L(t/h)/p\to e^t .          \tag{14}
$$
Failure of any full interval implies failure of the ring: deleting with fixed anchors is allowed, and the resulting crack of length at least $m-2$ forces growth. The converse can fail near the cuts.

For the error bound, delete one eligible fiber at a time. The first time a failed run reaches length $m-2$ it has length at most $2(m-3)+1$, since it joins at most two shorter runs. The new run failed internally: its adjacent sites are still intact and the earlier deletions inside had no help from outside across those sites. Such a run forces complete failure in **any** anchored interval containing it. Thus if missed by the full interval tests it either lies in the remainder or straddles a cut.

Each cut can be covered by a window of length $4m$ containing every such crossing run. Cover the remainder by a length $2L$ interval. The total error probability is at most
$$
          (b+1)p_{4m}(t/h)+p_{2L}(t/h)
                  =O_t(m/L+Lr_m)=o(1)
$$
using (13). All windows here are much shorter than the ring. Consequently the survival limit is
$$
          \lim (1-p_L(t/h))^b=\exp(-e^t).                           \tag{15}
$$
The same argument works for bounded $t$ varying with $m$ and tending to a limit. For two possibly dependent copies the cut errors are bounded by the sum of the two marginal errors.

\newpage

## 14. Coupling the two threshold arrays

Set $u=c/h$, so the displacement before reflection is $2u/m$, less than a rank width for large $m$. Given the first rank, the conditional position in its bin is uniform. Each adjacent rank is reached with probability $u$; a move out of the end of the rank list stays in the end bin. Hence the transition matrix is
$$
                          Q=I-u\mathcal L,
$$
where $\mathcal L$ is the path Laplacian on $1,\ldots,m$ (diagonal degrees, off-diagonal $-1$ on edges, zero elsewhere). The transitions are independent across sites. At any interior boundary $k/m$, each directed crossing has probability $u/m$. Thus the ranks of the pointwise minimum have the law in §5 with $a=u$, and those of the maximum have $a=-u$. Equation (15) proves the stated auxiliary limits.

Let $p_{12}$ denote the probability of **both** anchored intervals failing at length $L$ and $R_m(c)=p_{12}/p$. Independent blocks, inclusion-exclusion and §13 give
$$
    J_m(c)=(1-2p+p_{12})^b+o(1)=\exp(-2+R_m(c))+o(1).              \tag{16}
$$
Since failure with the stronger thresholds forces both failures, $R_m(c)\ge p_L(-u)/p\to e^{-c}$ in the sense of a lower bound on the liminf. This proves the lower bound of (4). It also proves the claim for $c_m\to0$ since $R_m\le1$.

To obtain equality one has to rule out a nonnegligible excess over that stronger-threshold event. The existence of a successful cascade for each of two inputs does not supply a single deletion sequence valid for both. The next sections give a single-sample way to measure the excess asymptotically.

\newpage

## 15. Spectral sample on threshold ranks

Let $f$ be the indicator of full failure in an anchored length $L$ interval. Use the inner product for uniform independent ranks, so $\langle f,f\rangle=p$. Take a real orthonormal eigenbasis of the path Laplacian in the one-site uniform inner product. The eigenvalues $\lambda_j$ lie in $[0,4]$ since the quadratic form is a sum of squared adjacent differences. Expand $f$ in the corresponding product basis with coefficients $\widehat f(\mathbf j)$.

Draw a basis label $\mathbf j$ with probability $\widehat f(\mathbf j)^2/p$ and put
$$
       X_m=\frac1h\sum_{i=1}^L \lambda_{j_i}.
$$
This is a weighted version of the spectral sample in noise sensitivity [4]. In particular the constant coefficient has probability $p$, which tends to zero. The coupling in §14 gives
$$
  R_m(c)=\frac{\langle f,Q^{\otimes L} f\rangle}{p}
      =\mathbb E\prod_i (1-c\lambda_{j_i}/h)
      =\mathbb E e^{-cX_m}+o(1).                                    \tag{17}
$$
Indeed for large $m$ each fraction is below one half. The product is between $\exp[-c X_m(1+8c/h)]$ and $\exp(-cX_m)$ by bounding the error in the logarithm. Their difference is uniformly $O_c(1/h)$.

Thus the dependence of two copies is encoded by a nonnegative variable from just **one** interval failure event. The distribution depends on $m$ but not on $c$. Concentration at one would suffice for (3). For necessity and for the upper bound in (4) we next estimate its moments.

\newpage

## 16. Counting weak sites given failure

Let $W$ count sites at rank one in the interval **before** deletion. We claim
$$
      W/h\longrightarrow 1\quad\text{in probability and in all fixed }L^k\text{ given } f=1.               \tag{18}
$$
The proof uses only real changes of the one-site law. For $0\le z\le1/4$ consider the unnormalized tilt
$$
                         Z(z)=\mathbb E[f(1+z)^W].
$$
This multiplies the mass at one by $1+z$, leaving the other masses unchanged. Hence $Z(z)\ge p_L(z)$ by comparison term by term with the rank law of §5, in which the last weight is reduced. After normalization the tilted one-site cumulative probabilities are $(k+z)/(m+z)$ for $k<m$, at most $(k+z)/m$. Failure is decreasing in each rank, so
$$
                   p_L(z)\le Z(z)\le(1+z/m)^L p_L(z).
$$
Choose $z=\exp(t/h)-1$ for any fixed $t\ge0$. We have $zh\to t$ and $zL/m\to0$. By (14),
$$
             \mathbb E[\exp(t W/h)\mid f=1]\longrightarrow e^t.
$$
Using $t=1,2$ gives convergence of $\exp(W/h)$ to $e$ in conditional mean square, hence $W/h\to1$ in probability. Exponential integrability gives each fixed moment as well.

In particular for each fixed $k\ge1$, writing $(W)_k$ for the falling factorial,
$$
 \sum_{i_1,\ldots,i_k}^{\rm distinct} m^{-k}\mathbb E f(1_{i_1},\ldots,1_{i_k})
           =\mathbb E[f(W)_k]=(1+o(1))p h^k .                        \tag{19}
$$
The notation on the left means forcing the indicated coordinates to rank one, averaging over all others. The tuples are ordered.

\newpage

## 17. First moment of the spectral sample

Write $\mathcal L_i$ for the path Laplacian acting on coordinate $i$. For a single coordinate, fixing the others, the section of $f$ is a monotone binary step or a constant. Thus its sum of squared successive differences is its first value minus its last value. This gives the exact identity
$$
      ph\,\mathbb E X_m
      =\sum_i\langle f,\mathcal L_i f\rangle
      =\sum_i \frac1m\mathbb E[f(1_i)-f(m_i)] .
$$
The rank-one sum is asymptotic to $ph$ by (19). Each last-rank term before division by $m$ is at most $p$ by monotonicity, so their sum after division is at most $pL/m=o(ph)$. It follows that
$$
                              \mathbb E X_m\to1 .                    \tag{20}
$$
In particular Jensen's inequality in (17) recovers the lower bound from §14 without identifying the maximum-threshold experiment with simultaneous failure.

For higher moments we use mixed differences. If $i_1,\ldots,i_k$ are distinct, then
$$
   \langle f,\mathcal L_{i_1}\cdots\mathcal L_{i_k} f\rangle
        =m^{-k}\mathbb E_{\rm rest}
                     \sum |\nabla_1\cdots\nabla_k f|^2,             \tag{21}
$$
where the sum uses all combinations of adjacent edges in the indicated coordinates and $\nabla$ means a consecutive difference along one coordinate. This follows from the factorization of the path Laplacian as the incidence matrix transposed times the incidence matrix, tensorized over sites. The expectation is over the remaining uniform ranks. The sum depends on the geometry of the set of rank values allowing breakdown.

\newpage

## 18. Two sites and two possible orders

Fix the ranks off $i,j$. Hold both sites permanently intact while running all other possible deletions. Record their two current loads in rank units (cap at $m$), say $a,b$. If both are then forced out and the remaining ordinary sites cannot all be deleted, no choice of the two ranks can give failure. Otherwise $f(1_i,1_j)=1$.

In the latter case, remove just $i$, still hold $j$ fixed and run the other deletions to exhaustion. Let $B\ge b$ be the new capped load at $j$. Interchange the roles to get $A\ge a$ at $i$. All four values depend only on the fixed ranks. For input ranks $x,y$ at $i,j$, respectively,
$$
       f(x,y)=1 \quad\Longleftrightarrow\quad
        (x\le a,\ y\le B)\quad\text{or}\quad(x\le A,\ y\le b).         \tag{22}
$$
Indeed if $i$ goes first among the two, its load cannot exceed $a$ before either goes. Postponing $j$ as long as possible gives it load $B$. Conversely these two conditions suffice: the indicated schedule removes both, and all remaining eligible deletions can then be completed by monotonicity. The other order gives the second rectangle.

A lower rectangle has mixed difference supported on at most its upper corner, with no contribution if either upper endpoint is $m$. For the union in (22) add the two rectangle indicators and subtract that of their intersection. Thus the sum of squared mixed differences is at most three. More precisely, when $A,B<m$, it is three if $A>a$ and $B>b$, and one otherwise. In the strict case the two positive corners and the negative corner are all distinct. If either rectangle contains the other, only one corner remains.

This calculation gives a way to see alternative triggers without simulating a second set of thresholds.

\newpage

## 19. Second moment and the alternative-trigger fraction

Sample an ordered distinct pair $i,j$ and the remaining ranks uniformly, **conditioned on** $f(1_i,1_j)=1$. Denote by $\theta_m$ the conditional probability that in (22)
$$
                       a<A<m,\qquad b<B<m.                          \tag{23}
$$
This law weights all tuples of two sites and background ranks passing the forced-failure test equally. It does not first choose a typical pair and then condition its background separately.

Saturated sections, with $A=m$ or $B=m$, have vanishing conditional probability. For example, $A=m$ on a nonempty section implies $f(m_i,1_j)=1$. Their total unnormalized contribution to the ordered sum with weights $m^{-2}$ is at most
$$
    \sum_{i\ne j}m^{-2}\mathbb E f(m_i,1_j)
          \le\frac{L}{m}\sum_j m^{-1}\mathbb E f(1_j)=o(ph^2),
$$
by monotonicity and (19). Interchange the sites for the other case. The normalizing sum is asymptotic to $ph^2$ by (19).

On expanding $ph^2\mathbb E X_m^2$ as the quadratic form of $(\sum_i\mathcal L_i)^2$, the same-site terms are bounded by $4\sum_i\langle f,\mathcal L_i f\rangle=O(ph)$ by the eigenvalue bound. The distinct ordered pairs give (21). By §18 the sum in each nonsaturated nonempty section is one plus twice the indicator of (23). Therefore
$$
                     \mathbb E X_m^2=1+2\theta_m+o(1)
                                  \le 3+o(1).                        \tag{24}
$$
The limit of the mean alone does not determine $\theta_m$. In particular the possibility of two different orders survives this calculation as a nonnegative term.

\newpage

## 20. Third moment and a uniform bound on joint survival

The third moments of $X_m$ stay bounded. In the cubic expansion, terms with repeated sites are bounded in total by a constant times the quadratic and linear forms already estimated, using the common product eigenbasis and $0\le\lambda_j\le4$.

For three distinct sites the same argument as §18 gives a union of at most six lower boxes. For each order, exhaust all other deletions with the remaining marked sites held fixed before testing the next site. The three successive caps are independent of the three input ranks. A final test that the rest can be deleted is necessary and sufficient. Conversely any successful ordering can be accelerated on the unmarked sites in this way, since loads do not decrease. Thus each order gives a box or the empty set.

Every nonempty intersection of these boxes is a lower box. By inclusion-exclusion the mixed difference has sum of absolute values at most $2^6-1$, so its squared norm is bounded by $(2^6-1)^2$, and zero for empty sections. Equations (19) and (21) now give $\mathbb E X_m^3=O(1)$. In particular the squares are uniformly integrable.

For $c>0$ let $Q_2$ be the quadratic interpolant to $e^{-cx}$ at zero and at three, matching also the derivative at three. For $x\ge0$ this is a majorant: the interpolation error is a negative third derivative times $x(x-3)^2/6$ at an intermediate point, by repeated Rolle's theorem. The quadratic coefficient is positive by strict convexity. Thus (20) and (24) bound the limsup of $\mathbb E Q_2(X_m)$ by its expectation under a random variable equal to three with probability $1/3$ and zero otherwise, of mean one and second moment three. Hence
$$
             \limsup_m\mathbb E e^{-cX_m}\le(2+e^{-3c})/3 .
$$
Insert this in (16)–(17) to finish (4).

\newpage

## 21. An equivalent question about two forced fibers

The following assertions are equivalent:

1. Equation (3) holds for every fixed $c>0$.
2. It holds for at least one fixed $c>0$.
3. $X_m\to1$ in mean square.
4. $\theta_m\to0$.

Only the implication from 2 to 3 needs further proof, by (16)–(17), (20) and (24). At the specified $c$, the expected excess over the tangent to $e^{-cx}$ at one tends to zero. This excess is nonnegative, vanishes only at one and is bounded away from zero on the nonnegative half-line outside each neighborhood of one. Thus $X_m\to1$ in probability. Uniform integrability of the squares from §20 finishes the proof.

In direct terms: pick two sites and a background on the length $L$ test interval as in §19, conditional on complete failure when the two sites are forced weak. Hold both fixed first. Can deletion of either site, with all ordinary consequences allowed, raise the load on the other in **both** directions with probability bounded away from zero along some subsequence, without saturating the loads? A positive answer would disprove (3), a negative answer would prove it.

This condition measures more than the geometric proximity of two weak fibers. A transfer to the other site can be mediated by a cascade. Nor is it enough to count weak fibers: (18) already gives their asymptotic number under conditioning, but it does not say which of them interact. Proving any estimate $\theta_m=o(1)$, without a specific rate, suffices.

\newpage

## 22. Checks on the one-interval calculation

**gaps.py** generates (7) and independently fills a table by conditioning on the last survivor. For length $n$, let $T_{nj}$ be the total rank weight of configurations ending in $j$ failed sites. The weights here are **not** divided by $m^n$. For $j<n$ one has
$$
     T_{nj}=T_{jj}\sum_{i=0}^{n-1-j} T_{n-1-j,i}\, mK^+_{ij},
       \qquad
     T_{nn}=m^n-\sum_{j<n} T_{nj},\qquad T_{00}=1.
$$
This is a version of the conditioning used in [1,2]. The program compares it to (7) in the short range and to direct simultaneous deletion of every rank word for twelve small parameter choices. It detects both tests suppressing the physical cutoff: for example at $m=5$, length six and $a=0$ the correct count is 11,360, whereas extending the linear holding weight would give 29,416. The short homogeneous sequence starts
$$
       1,\ 2,\ 8,\ 46,\ 336,\ 2930,\ 29416,\ 332158 .
$$
For $a=0$, $n(v_n-1-1/\sqrt n)$ was about $1.30464$ at 100 and $1.26360$ at 900, consistent with the limit $5/4$.

**prefix_check.py** computes the same positive-kernel table by truncated sums of weights and first moments, scaling to integers also at $a=\pm 1/4$. A separate comparison checked 600 entries against the full table. For $l=4m$, $a=0$, approximate ratios $p_l(0)/((l-g)r_m)$ were
$$
\begin{array}{c|rrrrr}
    m&12&24&48&96&192\\ \hline
    \text{ratio}&1.268&1.272&1.205&1.151&1.109 .
\end{array}
$$
These finite values illustrate the slow approach in (13). The limit proof does not use a fitted amplitude.

\newpage

## 23. Checks on the two-copy question

**overlap.py** directly counts failure by sequential deletion. For $m=4$ and length four, 212 of 256 words fail. At adjacent transition probability $u=1/8$, enumerating all ordered pairs of failed words with transition weights and applying the product transition matrix give the same integer numerator 833,958 for joint failure, with denominator $4^4 8^4$. Failure of the pointwise stronger sample has numerator 827,490. The program also compares first and second spectral moments from the discrete differences, the summed Laplacian and a separate numerical diagonalization of the one-coordinate matrix.

**two_sites.py** instead lists potential nonempty final survivor sets. At each member the threshold rank must exceed the distance between its preceding and following survivors or anchors. The existence of such a set prevents failure by monotonicity, and survival provides such a set. This yields the whole Boolean table without a cascade simulation.

For a nonempty two-site section in (22), its two intercepts on the first row and column give $A,B$. The area is less than $AB$ exactly when both increases are strict, since the missing area is $(A-a)(B-b)$. The script tests this and excludes saturation. For the smaller tables it independently counts sections with three nonzero mixed differences and compares failure indicators with sequential deletion. Using unordered site pairs divides both counts defining $\theta_m$ by two:
$$
\begin{array}{cc|rrr}
 m & L & \text{eligible} & \text{strict, unsaturated} &
       \text{saturated}\\ \hline
 4&5&636&16&615\\
 5&7&62571&3359&57980\\
 6&9&8727150&707680&7701653
\end{array}
$$
The two columns at right are disjoint subsets of the eligible ones. The saturation fraction is still large; the ratios in this small table should not be extrapolated. None of these programs proves the limiting claim (3).

\newpage

## 24. Sources and relation to earlier work

**[1]** M. Kloster, A. Hansen and P. C. Hemmer, [*Burst avalanches in solvable models of fibrous materials*](https://doi.org/10.1103/PhysRevE.56.2615), [preprint](https://arxiv.org/abs/cond-mat/9703170v1). Equations (27)–(30) specify the two-sided rule, uniform thresholds and fatal length. Sections III A–B analyze sequences of failures and use a last-gap recursion, in particular (47) and (59). The estimate (68) in §III C assumes no prior damage in the fatal region. Their Appendix B concerns the special coefficients for a single burst with equal length and magnitude, not all histories counted in (7).

**[2]** B. Q. Wu and P. L. Leath, [*Failure probabilities and tough-brittle crossover of heterogeneous materials with continuous disorder*](https://doi.org/10.1103/PhysRevB.59.4002), [preprint](https://arxiv.org/abs/cond-mat/9811044v1), especially the interior boundary construction and recursion (3), the discussion of the modified Gumbel fit near (12), and §III on boundary conditions.

**[3]** S. Pradhan, A. Hansen and B. K. Chakrabarti, [*Failure processes in elastic fiber bundles*](https://doi.org/10.1103/RevModPhys.82.499), [preprint](https://arxiv.org/abs/0808.1375v3), §IV, especially (229)–(234), for the context of local load redistribution and the load normalization.

**[4]** Z. Bartha and G. Pete, [*Noise sensitivity in bootstrap percolation*](https://arxiv.org/abs/1509.08454v1), introduction and discussion of spectral samples. Their critical occupation and input resampling problem is different from reflected perturbations of the strengths in a locally loaded bundle.

We use the classical model and conditioning on final gaps as inputs. The proposed question concerns two **coupled** realizations at one test load, not the one-copy logarithmic size effect, burst-size distribution or fatigue under repeated loading. No claim is made that the two-copy law holds in a different redistribution geometry.
