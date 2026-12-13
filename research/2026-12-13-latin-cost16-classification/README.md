# Balanced integer Gram perturbations of cost at most 16: computational classification and Latin determinant bounds

13 December 2026. Submitting contributor: Al G. (ORCID 0009-0005-1975-9900). AI-assisted computational research; independent expert review and historical priority are not established.

## Result

Two separate local enumerations, one via alternating closed walks and one via degree-matched positive/negative multigraphs, agree exactly on 20,757 distinct triples (cost, active dimension, nonzero spectral polynomial) for balanced symmetric integral zero-diagonal matrices of positive cost at most 16. A profile is not an isomorphism class.

| Cost | Profiles |
|---:|---:|
| 4 | 1 |
| 6 | 2 |
| 8 | 8 |
| 10 | 36 |
| 12 | 236 |
| 14 | 1758 |
| 16 | 18716 |
| Total | 20,757 |

The alternating-walk run processed 101,398,274 terminal visits before deduplication. The multigraph run completed 1,142 tasks. Separate set comparison: zero profiles unique to either method. SHA-256 of sorted profile triples serialized as compact JSON with integer coefficients: `e704ca01618d88068469e036a3dfaa322bc7e2cfc0fcdfe83e985b2677195738`.

For 29 even orders n≤100 with integral Gram mean, the determinant-square condition excludes every cost ≤16, including zero. The resulting necessary cost is at least 18 for nonsingular Latin squares: 8, 12, 14, 18, 20, 24, 30, 32, 36, 38, 42, 44, 48, 50, 54, 56, 60, 62, 66, 68, 72, 78, 80, 84, 86, 90, 92, 96, 98. Order 6 has a compatible cost-12 profile; orders 26 and 74 pass the ideal determinant-square test. Passing does not imply realizability.

## Mathematical reduction

Let A be a Latin square on 1,…,n, S=n(n+1)/2, mu=n²(n+1)/12, m=n(n+1)(2n+1)/6−mu. For integral mu, E=AAᵀ−mu I−mJ is symmetric integral, zero on the diagonal, and E1=0. Let C=sum_{i<j} E_ij². Because the upper-triangular entries sum to zero, C is even.

Expand each signed entry into same-sign unit edges. At each vertex the positive and negative degrees are equal. Pair incident opposite-colored half-edges. This decomposes the signed multigraph into alternating closed walks of even length at least four, since opposite signs cannot share one unordered edge. Total length is at most C. Enumerate every partition of even total length ≤16 into even parts ≥4 and every restricted-growth vertex identification with no loops or opposite-colored shared edges. This covers all eligible E up to relabeling and isolated zero rows. Partial cost increases monotonically, so pruning above 16 is valid. Keep the triple (C,v,P) with v active vertices and P the nonzero factor of det(tI+E); compute P by Newton identities using signed traces.

For rank r, det(AAᵀ)=S² mu^(n−1−r) P(mu). For integer A the result must be a square. Candidate exclusion uses integer square roots; the ideal case is P=1. A singular A has determinant zero. Completeness is supported by two different algorithms; an external audit is still pending.

## Determinant upper bounds

On the orthogonal complement of 1, Gram eigenvalues have mean mu and sum of squared deviations V=tr(E²)=2C. For the 29 orders, V≥36. For positive eigenvalues, contraction toward the mean to variance 36 cannot decrease the product by concavity of log. A maximizer at fixed mean and positive variance has at most two distinct values by the Lagrange multiplier equation 1/lambda = a+b lambda; zero eigenvalues give product zero. For d=n−1 and high-value multiplicity k, 1≤k<d, the two values are mu+sqrt(36(d−k)/(dk)) and mu−sqrt(36k/(d(d−k))). Take the largest multiplicity-weighted product. Since A is integral and A1=S1, det(A)/S is an integer by monic polynomial division. Multiply the floor of the square root of the product bound by S. Outward rational radical enclosures at resolution 10^-16 avoid floating-point errors.

| n | Computational upper bound |
|---:|---:|
| 8 | 27482112 |
| 12 | 89975179187712 |
| 14 | 355389547429112700 |
| 18 | 18577144791607196374251858 |
| 20 | 224203681547909350486184095740 |
| 24 | 77215213808529583293401487178081456800 |
| 30 | 3024023144760648386375420109027785364963627034098330 |
| 32 | 155574893580494760070047970385404321062780497401387637520 |
| 36 | 711082313659854574983263802003166302906031238539556700972931650420 |
| 38 | 61894674532998114362443633526563948152432014637138841096216615860876273 |
| 42 | 744382842283519172785042156899474379915729522581746415159831874862577581510446158 |
| 44 | 101338031897350556234571566952508990194085471111439803733135022051056420344199619080970 |
| 48 | 2802812416788761479175780225236197070138765674414965110279500058169021389202835240459529492410864 |
| 50 | 563078764292599649759141221928781479497018344512757872613835489843671974941916584332190317697377837525 |
| 54 | 32352210058139682993351851760559255335198230122266707676939625566600672265423523437826411095569096473517981665955 |
| 56 | 9171674206020294595755578745663761915131367089536316783842759688466641164957589829242045795382997159223313343972067020 |
| 60 | 1011016457360863743926430885269541896587504039288357167805342966980292113323077568236525527928299692192913536929171488251936417640 |
| 62 | 390349877102510007502276547619965671363251618656776287786769917647589631578038791326446218712458604186400770845216776703965137820297144 |
| 66 | 77443529435358138917783469525362904336292749589567128813658860478747567823393348849985799532836495334078533334661953501341491074033404290602901897 |
| 68 | 39563795708209946133771658104524370665026535011881423649606580086148945156410935454066936813175774479848119913773577472172861007835288315097451456520224 |
| 72 | 13404786557456784690845050088376338175077600076096606943109878333294335536187727343438435754120986477344970042500805989737674462623337744182796859861631658790212484 |
| 78 | 4899380224396935914231841477686362074030872932388467822187278308911800310383562197889986472726363597744599669333320274279624262099261184996429668317302563424698425542976017314715348 |
| 80 | 4094048727097025953730381008771418197951088739025144913724056762559190721300135906343595820083588961201368842844766711220142879222915946736372826037794712506742290431561327908550465732840 |
| 84 | 3570365389275234547656720827321258704337595305023643978528223061097256747812397967937763593287648770306706576746075546119885591525065142431280033808685392816296413872741588388872967479526253288636130 |
| 86 | 3712969158523781585372016166531783162257329238845481745122452553146380288249382928970206362859947244074289123963788090175531440520882617137297866495450232630988051694375010807568954727955361365612874543511 |
| 90 | 4938712605270133331133712049402988218453067404834450736123879059515822431420502679232242096881994146190442656027879966958136520538062468241749205946471307188323687825104231582675185151466606988457733531484704768614010 |
| 92 | 6297389153702151611691618518092041368949650533426442895571708161262413471200099075771805303670648676081599200750753921289437085781139842162128578729814702270817348422130768348076559088426801315033629821226629526950843256422 |
| 96 | 12425912756944699932663370624344591978822435731517860952005656183183147226931000425766114170711797206372025194957878854220557902670650466078060989231035336380137680114883281722417098308740916042767294772139597731073121325518189371448128 |
| 98 | 19176843359152908556114574180033562737041935025590456363662617540047560279635543024731340539523317568069460409759111641546423347750768904901640445429477628818597828526056866233918789106029906167006409277441557463712001838795347148005792847050 |

All numbers in this table were recomputed using integer arithmetic in the current pass. These are conditional on census correctness, not exact maxima or claims to improve every published bound. The earlier local cost-14 method gave 27,493,056 at n=8; this method gives 27,482,112.

## Reproduction

[Portable enumeration and square-condition test](replay.js): Node.js 18+, no external dependencies. Run node replay.js 8 for a small control, node replay.js 16 for full enumeration (expensive). The new port was tested through cost 8, matching the counts 1,2,8; its full run has not been executed. The two original HP implementations completed cost 16. Stored original summary SHA-256 values: `bc10435b91e4f379cbd4a6a895d5801542e460f4bcb4269b298a65e2ff404205`, `4d4d6a2ddf879c7fa3811283eccb02e3bb66967b5056900e43dfb790ccd6bafb`. Original archives are not yet mirrored. Literature comparison beyond [OEIS A309985](https://oeis.org/A309985) and the [Latin determinant discussion](https://math.stackexchange.com/questions/885481/maximum-determinant-of-latin-squares) remains necessary.

This is a single general classification study, distinct from the order-ten witness and the specific order-192 obstruction. No claim of independent acceptance.

## Extended order census through 100,000

The separate local exact square-condition census subsequently completed all 33,332 even orders 6≤n≤100,000 with integral Gram mean μ. For 33,240 orders it excludes costs ≤16, including zero; orders 6 and 192 have square-compatible low-cost candidates, and 90 orders have square ideal determinant.

The order-192 analysis now separately excludes the two cost-12 forms and the additional cost-16 form by rational Hasse invariants; see the [updated explicit certificates](../2026-12-13-order192-gram-obstruction/). Conditional on completeness of the underlying classification of profiles and these candidate forms, the final internal finite census is:

| Necessary squared spectral deviation | Orders |
|---:|---:|
| ≥36 | 33,241 |
| ≥24 (order 6) | 1 |
| 0 (ideal square test not excluded) | 90 |

These counts are disjoint. The 90 orders are not assertions of existence of a Latin square achieving the ideal. The variance statement concerns nonsingular squares; singular ones have zero determinant. [Aggregate source records and archive hashes](extended_census_summary.json). A complete external replay of the 100,000-order enumeration has not been released. The present pass independently checked the third order-192 Hasse certificate, but did not rerun the full finite census. No exact maxima or world-priority claims are made.
