import CaLaw.Rules.Labour
import CaLaw.Semantics.Labour
import CaLaw.Semantics.Bindings
import CaLaw.Semantics.Adapters

/-!
# CaLawSemantics: the optional semantic adapter library

Root of the optional `CaLawSemantics` Lake target. It is not in
`defaultTargets`: `lake build CaLaw` neither needs nor builds it.
Build it with `lake build CaLawSemantics`.
-/
