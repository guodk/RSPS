# First SD14 high-h4 Hurwitz-empty threshold refinement

Scope: first SD14 child only.  No file under
`/home/gdk/guodk/RSPR/workspace` was edited.

Method: exact rational tensor Bernstein upper bounds for `k2,Delta4` on the
closed slab `sigma <= h4 <= 23/1000`, using the full declared q-box and the
same rational isolating interval for `alpha` as the prior packet.  `PASS` means
the maximum Bernstein coefficient is `<= 0`.

## Requested threshold ladder

| sigma | exact maximum Bernstein upper bound | status |
|---|---:|---|
| `11/2000` | `845533500729824939110434426280585331331891/3094850098213450687247810560000000000000000` | FAIL |
| `3/500` | `554340187155382204725165089458705279865651/3094850098213450687247810560000000000000000` | FAIL |
| `13/2000` | `263085143330400443602916202962781099119411/3094850098213450687247810560000000000000000` | FAIL |
| `27/4000` | `117434472573957428015424428587052460266291/3094850098213450687247810560000000000000000` | FAIL |
| `139/20000` | `180564904741198146554938029028321182679/618970019642690137449562112000000000000000` | FAIL |
| `277/40000` | `15469820669679636877054478510028348838707/3094850098213450687247810560000000000000000` | FAIL |
| `139/20000` | `180564904741198146554938029028321182679/618970019642690137449562112000000000000000` | FAIL |
| `279/40000` | `-13664325947894002978347547093930247335117/3094850098213450687247810560000000000000000` | PASS |

No requested value below `279/40000` passes.

## Added useful refinement

| sigma | exact maximum Bernstein upper bound | status |
|---|---:|---|
| `139031/20000000` | `-208948782903714228902397073308968771709/1934281311383406679529881600000000000000000000` | PASS |

Improved certified high empty slab:

```text
FIRST_SD14_CHILD_HURWITZ_EMPTY_HIGH_SLAB = [139031/20000000,23/1000]
CERTIFICATE = k2,Delta4 <= 0 by exact Bernstein upper bound.
```

Updated remaining h4 interval, importing the previous low slab only as context:

```text
REMAINING_H4_INTERVAL = (1/200,139031/20000000)
```

No whole-SD14, shard, global theorem, counterexample, or obstruction claim is
made.

COMPUTATION_AUDITOR_DONE output=/home/gdk/guodk/project/InformalProver/research_outputs/computation_first_sd14_hurwitz_empty_threshold_refine_1.md
