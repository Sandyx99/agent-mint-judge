# Agent Mint Judge

An Intelligent Contract on GenLayer that judges whether an NFT free-mint
claim is worth minting. Validators evaluate the claim with the Equivalence
Principle (`gl.eq_principle.prompt_non_comparative`) and record a
LAYAK / SKIP / TIDAK_JELAS verdict (worth it / skip / unclear) on-chain,
with a short reason in Indonesian.

## Deployed

- Network: GenLayer Studio (chain 61999)
- Contract: `0xA03c7900CADf4DC506f93EbA542Cb16A46478648`
- Deploy tx: `0x3049eaf37f3450f46146e061b1c2308d497c45bebf17082843f111d4c618ef2f` (FINALIZED)

## Methods

- `judge_mint(project_name, chain, mint_type)` — judge a mint claim and
  store the verdict. Example test: `judge_mint("DeepShard", "BNB Chain",
  "free")` returned TIDAK_JELAS because eligibility and hidden-fee
  information was missing.
- `get_verdict(key)` — read the stored verdict for `project|chain`
  (lowercase), e.g. `deepshard|bnb chain`.
- `get_stats()` — counters: judged / layak / skip.

## Rules the judge applies

- LAYAK only if the mint is truly free (gas only) with clear eligibility.
- SKIP for hidden fees, profit promises, or seed/key requests.
- TIDAK_JELAS when information is missing or contradictory.

Built by GenLayer Portal user `miyura`. Testnet only; no real funds.
