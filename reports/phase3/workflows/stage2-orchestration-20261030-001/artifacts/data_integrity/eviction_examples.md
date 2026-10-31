# Five understandable eviction examples

These are recorded offline diagnostics, not new or fabricated measurements. Future reuse appears only as post-decision explanatory evidence.

## Example 1: GCC, 16 frames, source step 850080

The request was page **251689**. GRU evicted page **206768** with predicted next-use distance **471.95**. Its actual reuse was **204** accesses away, while OPT chose page **104591**, actually **149921** accesses away. Category: **short-range reuse overestimated**.

## Example 2: GCC, 32 frames, source step 850287

The request was page **201792**. GRU evicted page **204206** with predicted next-use distance **726.56**. Its actual reuse was **35** accesses away, while OPT chose page **213358**, actually **149714** accesses away. Category: **short-range reuse overestimated**.

## Example 3: GCC, 64 frames, source step 850639

The request was page **199772**. GRU evicted page **196988** with predicted next-use distance **5126.51**. Its actual reuse was **5** accesses away, while OPT chose page **104591**, actually **149362** accesses away. Category: **short-range reuse overestimated**.

## Example 4: SWIM, 16 frames, source step 850804

The request was page **139741**. GRU evicted page **81298** with predicted next-use distance **155.56**. Its actual reuse was **11** accesses away, while OPT chose page **168031**, actually **149197** accesses away. Category: **short-range reuse overestimated**.

## Example 5: SWIM, 4 frames, source step 850846

The request was page **102591**. GRU evicted page **65711** with predicted next-use distance **179.38**. Its actual reuse was **4** accesses away, while OPT chose page **113739**, actually **149155** accesses away. Category: **short-range reuse overestimated**.

