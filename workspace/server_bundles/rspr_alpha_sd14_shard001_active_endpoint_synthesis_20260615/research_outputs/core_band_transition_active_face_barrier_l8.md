# Alpha SD14 Transition Active-Face Barrier Diagnostic

classification: exploratory-diagnostic-not-proof-evidence

This diagnostic exports exact affine active-face coefficient vectors for the isolated transition band and runs a finite frozen-face minimax check. It is a local strategy artifact only: a positive point is just a candidate `p_*` for later Markov-Lukacs/Sturm certification, and a failed or nonpositive result is only a local barrier for the declared frozen matrix.

## Parameters

```text
rows: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_sd15_diagnostic_bundle_20260614/research_outputs/selector_probe_sd14_shard001_sd15_all_depth14_192.rows.jsonl
limit: 8
serial_filter: []
transition_slab: [4041/8192,4043/8192]
replay_slab: [4041/8192,2068993/4194304]
replay_vertex: k1
replay_index: (1, 1, 0, 1, 1, 0, 6)
degree: (1, 1, 1, 1, 1, 1, 6)
sidecar: /home/gdk/guodk/RSPR/workspace/server_bundles/rspr_alpha_sd14_shard001_active_endpoint_synthesis_20260615/research_outputs/core_band_transition_active_face_barrier_l8.sidecar.jsonl
```

## Reproduced Active Set

```text
rows_loaded: 8
terminal_active_cuts: 28
replay_left_edge_cuts: 8
total_frozen_face_records: 36
left_edge_selector: (1,1/1000000,11333250546159149130205245370114698448222273359369798239182652351537637661918407035824739520261201959856325426399651514505917844297343569683812233368828504048073325801995848236203149530357690811060243204834901692802425203975766560113105022111222630448105461981897434931012998434225829991411/11641740504031521822177445471422254803986956327623886732234286496253061486361462622981547468847359438428299307453724422566323903400572821891109284028136726100557030694248038750325189756369727846929230770210589198734745597629501384838292980534139758878298386863079520681954527969066701000000,1952711246522178519856414817509980065902167123863269432511984909195741338068895432953028961004625152789648687961565315919153057878857208802782241167795721572090731753738999063801123383677262556075490877088234356223010867371210693/189960811287865603953967467425479040366160001606512049906365269494629277794908537062768080498301878798993208524257375511507328356751234930479748919889031525160967838561436094041711959877549514207415416755692012151640897723000000,1/1000000,10)
right_edge_selector: (1,1/1000000,20000,93943583630944502953998220806393927845943514152972618929213727398957769284019219801900786686426335662954889263264875274563516358482213485572747157/9154347374173341040801928330168565792039774731134272340630510616296855704705390275135950240698148200792762041400814498673504175395617308359250000,1/1000000,10)
cycle=1 status=global_coeff_residual active_cuts=20 t=0 global_min=-4458537880200771164502959261622858255163537064117962201086273278158697361981007652182449569687493677420196527407105396808475101442973982694300964369699378579405050239926190110927286708939766748812216928791557649949054011996183256304803886073139037724249315411856418842195838169100895327489842735247/31297179388622699348416416326228830526632236930560345674404933165973933975749202412801350570235360987624266310744414979394858396069211077909570710460892500176682908751914376230380247261386921856544731270519958827108032461526215098148344139248683723056496916710924285472448728290209962072735744000000000000 attempted=199601 feasible_float=30 added=8
cycle=2 status=global_coeff_residual active_cuts=28 t=0 global_min=-61956952557413808508039263088067307300817313504096733472979321907098490517597536318973292104990495420994862047881832892148350635052133625264732172091780951442779/121684121660380917280107525494786583553936706368491334141305366965675795821761453549642320135930182738367367990692896468672193885595334872446247720053637120000000000000 attempted=199959 feasible_float=27 added=8
cycle=3 status=active_lp_failed active_cuts=28 t=- global_min=- attempted=199996 feasible_float=38 added=0
```

## Face Counts

```text
terminal_active_shapes:
  k4 (1, 1, 1, 1, 1, 1, 1): 3
  k4 (1, 1, 1, 1, 1, 1, 4): 3
  k4 (0, 1, 1, 1, 1, 1, 1): 2
  k4 (0, 1, 1, 1, 1, 1, 4): 2
  k2 (1, 1, 1, 1, 1, 1, 3): 1
  k2 (0, 1, 1, 1, 1, 1, 3): 1
  k4 (1, 1, 1, 1, 1, 1, 0): 1
  k4 (0, 1, 1, 1, 1, 1, 0): 1
  k3 (1, 1, 1, 1, 1, 1, 6): 1
  k3 (0, 1, 1, 1, 1, 1, 6): 1
  k2 (1, 1, 1, 1, 1, 1, 0): 1
  k2 (0, 1, 1, 1, 1, 1, 0): 1
  k2 (1, 1, 1, 1, 1, 1, 6): 1
  k2 (0, 1, 1, 1, 1, 1, 6): 1
  k1 (1, 1, 1, 1, 1, 1, 6): 1
  k1 (0, 1, 1, 1, 1, 1, 6): 1
  k4 (1, 1, 1, 1, 1, 0, 1): 1
  k4 (0, 1, 1, 1, 1, 0, 1): 1
  k4 (1, 1, 0, 1, 1, 1, 1): 1
  k4 (1, 1, 1, 1, 1, 0, 4): 1
  k4 (0, 1, 1, 1, 1, 0, 4): 1
  k4 (1, 1, 0, 1, 1, 1, 4): 1
replay_shapes:
  k1 (1, 1, 0, 1, 1, 0, 6): 8
serial_counts:
  serial 15999969: 1
  serial 15999970: 1
  serial 15999971: 1
  serial 15999972: 3
  serial 15999973: 1
  serial 15999974: 1
  serial 15999975: 5
  serial 15999976: 23
```

## Frozen Minimax Results

Fixed projection imposes `p_iL=p_iR=p_i` on the exported affine cuts.

```text
fixed_projection_status: no_feasible_vertex_found
fixed_projection_margin_t: -
fixed_projection_attempted: 299988
fixed_projection_feasible_float: 7635
fixed_projection_checked_exact: 30
affine_endpoint_status: no_feasible_vertex_found
affine_endpoint_margin_t: -
affine_endpoint_attempted: 200000
affine_endpoint_feasible_float: 54
affine_endpoint_checked_exact: 30
```

## Interpretation

No feasible exact fixed-projection vertex was found under the configured finite vertex-sampling budget. This is not an infeasibility certificate. The sidecar preserves the exact matrix needed for a stronger solver or exact dual attempt.

## Active Face Ledger

```text
1: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 3) fixed_signs=++--++
2: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 3) fixed_signs=++--++
3: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 0) fixed_signs=+--++-
4: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 0) fixed_signs=+--++-
5: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k3 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+
6: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k3 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+
7: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 0) fixed_signs=+--++-
8: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 0) fixed_signs=+--++-
9: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+
10: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k2 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=-++--+
11: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k1 index=(1, 1, 1, 1, 1, 1, 6) fixed_signs=--++--
12: source=affine_active_lp_terminal cycle_added=0 serial=15999976 slab=[4041/8192,4043/8192] vertex=k1 index=(0, 1, 1, 1, 1, 1, 6) fixed_signs=--++--
13: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 1) fixed_signs=+--++-
14: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 1) fixed_signs=+--++-
15: source=affine_active_lp_terminal cycle_added=1 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 1) fixed_signs=+--++-
16: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 0, 1) fixed_signs=+--++-
17: source=affine_active_lp_terminal cycle_added=1 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 1) fixed_signs=+--++-
18: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 0, 1) fixed_signs=+--++-
19: source=affine_active_lp_terminal cycle_added=1 serial=15999972 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 1) fixed_signs=+--++-
20: source=affine_active_lp_terminal cycle_added=1 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 0, 1, 1, 1, 1) fixed_signs=+--++-
21: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 4) fixed_signs=+--++-
22: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 4) fixed_signs=+--++-
23: source=affine_active_lp_terminal cycle_added=2 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 4) fixed_signs=+--++-
24: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 0, 4) fixed_signs=+--++-
25: source=affine_active_lp_terminal cycle_added=2 serial=15999975 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 1, 4) fixed_signs=+--++-
26: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(0, 1, 1, 1, 1, 0, 4) fixed_signs=+--++-
27: source=affine_active_lp_terminal cycle_added=2 serial=15999972 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 1, 1, 1, 1, 4) fixed_signs=+--++-
28: source=affine_active_lp_terminal cycle_added=2 serial=15999976 slab=[4041/8192,4043/8192] vertex=k4 index=(1, 1, 0, 1, 1, 1, 4) fixed_signs=+--++-
29: source=affine_active_replay_left_edge cycle_added=None serial=15999969 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
30: source=affine_active_replay_left_edge cycle_added=None serial=15999970 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
31: source=affine_active_replay_left_edge cycle_added=None serial=15999971 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
32: source=affine_active_replay_left_edge cycle_added=None serial=15999972 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
33: source=affine_active_replay_left_edge cycle_added=None serial=15999973 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
34: source=affine_active_replay_left_edge cycle_added=None serial=15999974 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
35: source=affine_active_replay_left_edge cycle_added=None serial=15999975 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
36: source=affine_active_replay_left_edge cycle_added=None serial=15999976 slab=[4041/8192,2068993/4194304] vertex=k1 index=(1, 1, 0, 1, 1, 0, 6) fixed_signs=--++--
```
