# Exact residual certificates for C(41,7,2)
**Status: research review draft. Not a claim of a new covering-number record, peer review, or external verification.**
20 December 2026: all 35 supplied Farkas inequalities passed exact replay on both Mac and the execution environment. The full portable replay on HP completed 7,245 profiles; weak tests left 35 nonsimple residual profiles, exactly matching the certificate set. See full_receipt.json. The structural lemmas needed for the simple-cycle argument and prior-art/priority checks remain separate review gates.
Run `python verify.py` (assertions enabled); or `python verify.py --full` to regenerate the complete cycle banks, test the simple profiles, and check surviving profiles.
Files: verify.py, simple_verifier.py, farkas_certificates.json, residual_receipt.json, full_receipt.json, review-draft.tex.
Research direction: Aleksandr Gaifi. AI-assisted derivation, implementation and drafting. No independent expert endorsement has been obtained.
