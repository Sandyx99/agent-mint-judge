# v0.4.0
# { "Depends": "py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0" }

import genlayer as gl
from genlayer.types import *


class AgentMintJudge(gl.contract.Contract):
    owner: Address
    total_judged: u256
    total_layak: u256
    total_skip: u256
    verdicts: gl.storage.TreeMap[str, str]
    last_verdict: str

    def __init__(self):
        self.owner = gl.message.sender_address
        self.total_judged = u256(0)
        self.total_layak = u256(0)
        self.total_skip = u256(0)
        self.last_verdict = ""

    @gl.public.write
    def judge_mint(self, project_name: str, chain: str, mint_type: str) -> str:
        def ask() -> str:
            return (
                "Project: " + project_name + "\n"
                "Chain: " + chain + "\n"
                "Mint type claimed: " + mint_type
            )

        task = (
            "You are an on-chain judge for NFT free-mint claims. Given a "
            "project name, chain, and claimed mint type, decide if an "
            "ordinary holder should mint it. LAYAK only if the mint is "
            "truly free (gas only) with clear eligibility. SKIP if there "
            "are hidden fees, profit promises, or seed/key requests. "
            "TIDAK_JELAS if information is missing or contradictory. "
            "Answer with ONLY a JSON object: "
            '{"verdict": "LAYAK" or "SKIP" or "TIDAK_JELAS", '
            '"reason": "one short sentence in Indonesian"}'
        )
        criteria = (
            "Valid only if a single JSON object with verdict exactly one "
            "of LAYAK, SKIP, TIDAK_JELAS and one short Indonesian reason, "
            "following the task rules against the input. Reject invented "
            "facts."
        )
        result = gl.eq_principle.prompt_non_comparative(
            ask, task=task, criteria=criteria
        )
        key = (project_name + "|" + chain).lower()
        self.verdicts[key] = result
        self.last_verdict = result
        self.total_judged = self.total_judged + u256(1)
        if '"LAYAK"' in result:
            self.total_layak = self.total_layak + u256(1)
        elif '"SKIP"' in result:
            self.total_skip = self.total_skip + u256(1)
        return result

    @gl.public.view
    def get_verdict(self, key: str) -> str:
        return self.verdicts.get(key.lower(), "")

    @gl.public.view
    def get_stats(self) -> str:
        return (
            "judged=" + str(int(self.total_judged))
            + " layak=" + str(int(self.total_layak))
            + " skip=" + str(int(self.total_skip))
        )
