# W40 technical findings: controller resolution

The [independent review](w40-technical-review-001.md) of `3757dbd8f99e47cd451dc8649f6d5ac225b65e2d` found two gaps in the ledger checker. Its report and [machine evidence](w40-technical-evidence-001.json) are preserved unchanged at `31a49eb79110ab2b5f2d81d77c2577802c33adc9`. The committed learner records themselves did not have these defects.

| Finding | Change | Evidence |
|---|---|---|
| T1: the candidate could rewrite the review it cited | Bind the receipt to the independent evidence commit `b48d48a1aa7d6db62fe2ccd2b277e3766654c1ef`; compare the decisions revision, verdict, facets and finding dispositions. Require the candidate to cite and retain the original blobs for the 004 acceptance, report, coverage and structured evidence. | The positive control still passes. The four reported deviations now fail independently; so do altered report bytes, altered coverage bytes and a missing report citation. |
| T2: the receipt could claim authority never granted | Require exactly `checkpointReady: false`, `checkpointAuthority: null`, and `deviceMediaReleaseOrOrdinaryActivationApproval: false`. | Separate tests reject changes to each field. |

Before the fix, two new real-record tests produced nine failing subcases (the checker did not reject any of them). After the fix, all 611 tests passed. In a separate controller rerun of the reviewer's original in-memory audit overlays plus three evidence checks, the genuine control passed and all 25 altered candidates were rejected. These are function-level inputs, not fabricated commits or negative CLI runs.

No learner, decision, receipt, tracking, progress or manifest bytes changed. Review 002 remains withdrawn; 003 rejected its snapshot; only 004 accepts `f52d6b1669cf482861b5f385698842cef6bc54ac`, with qualifications. This controller record does not grant independent technical clearance or checkpoint, device, media, activation or release approval.
