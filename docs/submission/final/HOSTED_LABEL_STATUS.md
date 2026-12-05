# Hosted-label status

The durable journal is `fine_tuning/gpt-oss-full-journal`. It contains seven
request/response pairs: six complete mechanically valid responses and one
incomplete response. The six successful responses are preserved in
`fine_tuning/gpt-oss-full-recovered-partial`; together with the three inherited
pilot drafts, that recovery directory contains nine hosted drafts. All are
unreviewed and all six recovered full-score drafts abstain on every dimension.

There are 290 unattempted targets in the full run. The incomplete response must
not be silently discarded or retried as though it never happened. Its
reservation and raw response remain in the journal. Account tier, remaining
quota and cost are not established by local files; no paid call is claimed.

Safe continuation requires a verified provider/free-tier session, preservation
of the existing journal, and one eligible request at a time with raw response,
usage and integrity metadata. Stop on rate limits, truncation, invalid schema,
unexpected billing or ambiguous request state. Hosted drafts are not human
reviews and must not be presented as such.
