# Tracing USDT Token Group G in the $225.3M DOJ Crypto Confidence Scam Forfeiture

Hands-on trace of one of the seven Ethereum addresses named in *United States v. Approximately 225,364,961 USDT* (D.D.C., No. 1:25-cv-01907-AHA). Everything here comes from public court records and public Etherscan data, with no proprietary tools or non-public information.

**Subject address:** `0x82E1d4DDd636857Ebcf6a0e74B9b0929C158D7FB` (USDT Token Group G)
**Amount named in the complaint:** 87,464,642.259005 USDT

## Case background

On June 18, 2025, DOJ filed a civil forfeiture complaint against more than $225.3 million in cryptocurrency, mostly USDT, tied to crypto investment fraud ("pig butchering") schemes. The U.S. Secret Service called it the largest crypto seizure in its history, and DOJ credited Tether with helping trace and freeze the funds. The complaint splits the funds across seven USDT addresses, labeled Token Group A through G.

## Key findings

### 1. On-chain balance matches the complaint to the decimal

| | Transfers | USDT |
|---|---|---|
| Inflows | 1,679 | 149,014,042.259005 |
| Outflows | 15 | 61,549,400.000000 |
| **Net balance** | | **87,464,642.259005** |

The net balance matches the complaint figure for Token Group G down to the last decimal. USDT moved through this address between May 20, 2022 and September 20, 2023, and nothing has moved since.

### 2. Tether froze the address

Calling `isBlackListed` on the USDT contract (`0xdAC17F958D2ee523a2206206994597C13D831ec7`) for this address returns `true` as of December 7, 2026. The funds can't move, which lines up with the seizure. Screenshot: [`evidence/usdt_isBlackListed_query_2026-12-07.pdf`](evidence/usdt_isBlackListed_query_2026-12-07.pdf)

### 3. Funds came in two distinct phases

**Phase 1: Repeated ~$50K deposits (May 20 – June 10, 2022).** Roughly 84.5M USDT arrived across about 1,670 transfers from six high-volume exchange addresses, with a median transfer around 50,000 USDT from each. One sender alone accounted for 1,172 transfers and 59.0M USDT over three weeks.

| Sender | Etherscan label | Transfers | USDT | Active |
|---|---|---|---|---|
| `0x5041ed759dd4afc3a72b8192c143f72f4724081a` | OKX hot wallet (`OKX 7`) | 1,172 | 58,997,201 | May 20 – Jun 10, 2022 |
| `0xdfd5293d8e347dfe59e90efd55b2956a1343963d` | Binance hot wallet (`Binance 16`) | 120 | 5,981,157 | May 21 – May 27, 2022 |
| `0x56eddb7aa87536c09ccc2793473599fd21a8b17f` | Binance hot wallet (`Binance 17`) | 99 | 4,981,353 | May 21 – May 27, 2022 |
| `0x28c6c06298d514db089934071355e5743bf21d60` | Binance hot wallet (`Binance 14`) | 90 | 4,959,699 | May 21 – May 27, 2022 |
| `0x21a31ee1afc51d94c2efccaa2092ad1028285549` | Binance hot wallet (`Binance 15`) | 99 | 4,925,230 | May 21 – May 30, 2022 |
| `0x9696f59e4d72e237be84ffd425dcad154bf96976` | Binance hot wallet (`Binance 18`) | 92 | 4,627,687 | May 21 – May 27, 2022 |

Thousands of near-identical ~$50K transfers from OKX and Binance hot wallets over a few weeks look like structured withdrawals from exchange accounts, likely split to stay under per-transaction withdrawal limits.

**Phase 2: Three large single-source deposits (July 2022 – January 2023).** After the steady deposits stopped, three transfers brought in 64.5M USDT, each from a different address that sent nothing else here:

| Date (UTC) | Sender | USDT |
|---|---|---|
| Jul 20, 2022 | `0xc6969e6c213c9d5e54ceacc4bfe086d205d634a2` | 13,907,677 |
| Sep 4, 2022 | `0x77c2733991bf584ee7ee04765e959a5e465017d6` | 6,045,700 |
| Jan 15, 2023 | `0xdd793e706637520b673035a2251906a119c1161a` | 44,568,016 |

### 4. The operator sent a test transfer before almost every large move

Seven of the large transfers, in both directions, followed a small test transfer (100 USDT, once 121.79) to the same counterparty 2 to 8 minutes earlier. That's a consistent operator habit tying activity together across more than a year. Full list: [`output/test_transfer_pairs.csv`](output/test_transfer_pairs.csv)

| Test (UTC) | Main transfer | Direction | Gap |
|---|---|---|---|
| May 31, 2022 03:40 | 13,000,000 to `0xe9055cc3…` | out | 6.9 min |
| Jun 1, 2022 08:06 | 21,210,000 to `0xe9055cc3…` | out | 4.9 min |
| Jun 7, 2022 04:21 | 10,100,000 to `0xe9055cc3…` | out | 3.6 min |
| Jul 20, 2022 06:11 | 13,907,677 from `0xc6969e6c…` | in | 2.6 min |
| Sep 4, 2022 04:52 | 6,045,700 from `0x77c27339…` | in | 8.2 min |
| Jan 15, 2023 14:54 | 44,568,016 from `0xdd793e70…` | in | 6.6 min |
| Sep 20, 2023 06:15 | 8,645,000 to `0x5d390d57…` | out | 1.8 min |

### 5. Most outflows went to one address

Of the 61.5M USDT that moved out, 47.47M went to `0xe9055cc3fbfe98cf6a49ca238d3a8057a0513020` across eight transfers between May 31 and June 8, 2022, while Phase 1 deposits were still coming in. The remaining outflows were 5.43M to `0x8776fca9…` (Aug 31, 2023) and 8.645M to `0x5d390d57…` (Sep 20, 2023), the last real movement before the freeze.

### 6. Address poisoning hit the history after the final outflow

Right after the 8.645M transfer to `0x5d390d57…36e4` on September 20, 2023, zero-value USDT transfers appear from the subject address to three look-alike addresses:

- `0x5d3711ff…36e4` (Sep 20, 2023, 7 minutes later)
- `0x5d39fb37…36e4` (Sep 24, 2023)
- `0x5d3e5953…36e4` (Sep 24, 2023)

Each matches the prefix and suffix of the real recipient's address. Zero-value transfers don't move funds. They pollute address history so someone might paste the wrong address later. I filtered them out as noise for tracing, though they show how visible high-value wallets get targeted. Full list: [`output/zero_value_lookalike_transfers.csv`](output/zero_value_lookalike_transfers.csv)

### 7. Noise ruled out

- **64 non-USDT token transfers** (Do Kwon Inu, FOMC, Rammstein, and others) are unsolicited airdropped spam tokens and don't affect USDT provenance. List: [`output/excluded_spam_tokens.csv`](output/excluded_spam_tokens.csv)
- **ETH gas funding** came from an OKX-labeled address. That funded transaction fees, not the USDT flows.
- **Zero-ETH transactions with promotional input data** (including two on May 23, 2025) are spam messages sent to a high-profile address, not fund movements.

## Flow summary

```mermaid
flowchart LR
    A["OKX + Binance hot wallets<br/>~1,670 transfers of ~50K<br/>84.5M USDT<br/>May–Jun 2022"] --> G
    B["0xc6969e6c…<br/>13.9M · Jul 2022"] --> G
    C["0x77c27339…<br/>6.05M · Sep 2022"] --> G
    D["0xdd793e70…<br/>44.57M · Jan 2023"] --> G
    G["USDT Token Group G<br/>0x82E1…D7FB"] --> E["0xe9055cc3…<br/>47.47M · May–Jun 2022"]
    G --> F["0x8776fca9…<br/>5.43M · Aug 2023"]
    G --> H["0x5d390d57…<br/>8.645M · Sep 2023"]
    G --> Z["Frozen by Tether<br/>87,464,642.26 USDT"]
```

## Red flags and typologies

- **Structured exchange withdrawals:** thousands of near-identical ~$50K transfers over a few weeks.
- **Consolidation:** many sources feeding one address that built up an eight-figure balance.
- **Test transactions:** a small transfer before each large one, repeated over 16 months.
- **Single-use funding addresses:** three addresses that each sent one large amount and nothing else.
- **Long dormancy after heavy activity:** the address went quiet with 87M still in it.
- **Address poisoning:** zero-value transfers to look-alike addresses after a large outflow.

## What I would escalate

If I saw this address in a review, the balance, the structured deposits, and the overlap with the complaint would make it a priority escalation to the financial crimes or threat intel lead. I'd package the transaction hashes, timestamps, amounts, and counterparty list from this write-up. Because the Phase 1 senders are OKX and Binance hot wallets, the next ask would be to those exchanges for the accounts behind the withdrawals, since that's likely where victim funds were first collected. For the outflow to `0xe9055cc3…`, I'd check whether those funds reached an exchange or issuer that could still freeze them, and support a SAR or law enforcement referral as applicable.

## Next steps

This write-up covers the subject address and its direct counterparties. Next I'm tracing the three Phase 2 senders and the main outflow address (`0xe9055cc3…`) back further, and comparing what I find to the laundering steps described in the complaint.

## Reproducing this

```bash
pip install pandas
python analysis/summarize_transfers.py
```

The script reads the Etherscan export in `data/` and writes the tables in `output/`.

## Sources

- U.S. Attorney's Office for the District of Columbia, [Largest ever seizure of funds related to crypto confidence scams](https://www.justice.gov/usao-dc/pr/largest-ever-seizure-funds-related-crypto-confidence-scams) (June 18, 2025)
- U.S. Department of Justice, Office of Public Affairs, [United States Files Civil Forfeiture Complaint Against $225M in Funds Involved in Cryptocurrency Investment Fraud Money Laundering](https://www.justice.gov/opa/pr/united-states-files-civil-forfeiture-complaint-against-225m-funds-involved-cryptocurrency)
- *United States v. Approximately 225,364,961 USDT*, D.D.C., No. 1:25-cv-01907-AHA, Verified Complaint for Forfeiture In Rem (filed June 18, 2025)
- Etherscan: [subject address](https://etherscan.io/address/0x82e1d4ddd636857ebcf6a0e74b9b0929c158d7fb), [USDT contract](https://etherscan.io/address/0xdac17f958d2ee523a2206206994597c13d831ec7#readContract)
