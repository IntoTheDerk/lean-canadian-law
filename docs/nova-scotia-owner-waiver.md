# Nova Scotia owner waiver

The project owner explicitly waived the separate-approver requirement for
his own Nova Scotia work. This applies only to the seven block IDs in
`NOVA_OWNER_KEYS`. It does not assert an independent review or legal accuracy.

For each layer, the owner must author and merge the PR and post the exact
head attestation before merging:

`Nova Scotia owner approval: <block-id> <layer> <head-sha>`

The worker checks the owner account, timestamp, single added artifact,
unchanged merged content, and absence of requested changes. A new head
requires a new attestation. Claims, prerequisite receipts, layer order,
and normal branch checks remain in force. The waiver does not establish
source accuracy, proof validity or bilingual equivalence.
