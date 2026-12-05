# Representative GPT-OSS pilot: stopped on network error

The authorized pilot started with the v4 OpenAPI authentication demand request,
using `openai/gpt-oss-20b`, low reasoning, strict schema, check-level citations,
and a batch size of one. The approved rubric and full payload are bound in
`representative-gpt-oss-openapi-journal`. The pre-existing OpenAPI assessment
finds checks 1 and 4 supported and checks 2, 3 and 5 unknown; with fewer than
three assessed checks the correct outcome is abstention, not a negative label.

The first provider attempt failed locally with `URLError` / Windows socket
permission error 10013. No response was received, no model judgment or usage
was observed, and the runner retained its request reservation. Treat the
request as uncertain under the journal protocol; do not delete it or create a
new journal to retry it. The run stopped immediately: one attempted request,
zero responses, zero validated judgments. The error alone does not establish
provider billing or account state. All prior journals are unchanged.

## Offline assessment of multi-dimension batching

The current `--batch-size` controls how many *separate* dimension calls an
invocation sends; it does not combine dimensions or enforce a 90-second gap.
Batch sizes above one therefore cannot satisfy the requested pacing. A possible
future design would send two dimensions in one request, with an explicit fixed
dimension set and five independently cited check objects per dimension. It must
validate exact dimension membership, uniqueness, every check and citation,
completion status, and the unchanged abstention rule, followed by human review
of whether each cited excerpt actually supports each judgment. Schema validity
alone cannot establish that support. A truncated or invalid response, provider
error, rate limit, uncertain reservation, or unsupported judgment must stop the
pilot without retrying or salvaging parts as labels. Larger responses may exceed
the existing 800-token output cap, and shared errors can invalidate both
dimensions. The current runner, journal binding, export and provenance replay
assume one dimension per request and must be redesigned and tested offline
before batching is used. No multi-dimension call was made or validated here.
