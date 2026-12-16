URL: https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot (official Ledger support page text, extracted via search engine)

Links:
1. [Ledger security update: Bitcoin Taproot](https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot)
2. [Ledger Patched Bitcoin Taproot Flaw Weeks Before Disclosure](https://cointelegraph.com/news/ledger-bitcoin-taproot-flaw-patched-november)
3. [CHANGELOG.md](https://github.com/LedgerHQ/app-bitcoin-new/blob/develop/CHANGELOG.md)
4. [Ledger confirms flaw in older Bitcoin app versions, urges affected Taproot users to move funds today | The Block](https://www.theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711)
5. [Ledger Users Warned of Suspected Taproot Vulnerability](https://cointelegraph.com/news/outdated-ledger-users-warned-of-possible-bitcoin-taproot-security-flaw)

Synthesis:
Ledger’s official update says: if you sent Bitcoin from a bc1p Taproot address using a Ledger Bitcoin app older than 2.6.0, update the app to 2.6.0 first, then move the funds to a new seed or a different bc1q account; verify the destination on the device. Your recovery phrase is unaffected. Native SegWit, nested SegWit, legacy, and Taproot accounts that only received funds are not at risk. [1]

Highlights:
<result id="1">
<title>Ledger security update: Bitcoin Taproot</title>
<url>https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot</url>
<content>Ledger security update: Bitcoin Taproot

# Ledger security update: Bitcoin Taproot

 Last updated: 12/11/2026

If you use Bitcoin Taproot (bc1p) and have sent bitcoin from an address using a Ledger Bitcoin app older than 2.6.0, treat the whole account as potentially at risk and move your funds today.

Your secret recovery phrase is not affected.

Native SegWit (bc1q), nested SegWit, legacy, and Taproot accounts that have only received bitcoin are not at risk.

## What to do:

For Ledger Nano S Plus, Ledger Nano X, Ledger Nano Gen5, Ledger Flex and Ledger Stax users, follow these steps in order:

1. Update the Ledger Bitcoin app to the 2.6.0 version (and Ledger OS first if required to reach that Bitcoin app) in Ledger Wallet.
2. Only then, move your Taproot funds:

- Recommended: Move your funds to a new seed generated on your device running Bitcoin app 2.6.0.
- At minimum: Move your funds to a different account or a bc1q address. The next address in the same Taproot account is not enough.
- Always verify the destination address on your device screen.

Ledger Nano S users: Move your Taproot funds now to a Native SegWit (bc1q) account, with a fee high enough for quick confirmation, and verify the address on your device screen. Do not use Taproot on the previous account again. If you have Ordinals, Inscriptions and Runes, move them with an Ordinals-aware wallet (such as Xverse) to a new seed first, then move the remaining BTC. This is crucial to ensure your Ordinals, Inscriptions and Runes are not lost permanently. If you have any questions about this, please reach out to Ledger Support. 

Here is a Ledger Support article on how to install, uninstall and update apps: https://support.ledger.com/article/4404382258961-zd

For privacy and security, avoid reusing Bitcoin addresses. Address reuse links your transactions and piles signatures onto one key. Ledger Wallet generates new Bitcoin addresses automatically, and one recovery phrase covers them all.

Ledger will provide any further updates through official channels.

Only update through Ledger Wallet. Ledger will never call, DM, or ask for your 24-word recovery phrase. If someone does, it's a scam.</content>
</result>

<result id="2">
<title>Ledger Patched Bitcoin Taproot Flaw Weeks Before Disclosure</title>
<url>https://cointelegraph.com/news/ledger-bitcoin-taproot-flaw-patched-november</url>
<published_date>2026-12-11</published_date>
<content># Ledger says Bitcoin Taproot flaw was patched in November

Latest News Published Dec 11, 2026

Ledger faces questions over its November security update after publicly acknowledging a Bitcoin Taproot vulnerability following reports of stolen funds.

Update (Dec. 11, 12:35 pm UTC): This article has been updated to include additional commentary from Ledger.

Ledger fixed a security flaw affecting Bitcoin Taproot addresses in November, weeks before publicly confirming the vulnerability on Friday, the hardware wallet maker told Cointelegraph.

Ledger acknowledged the vulnerability in a Friday post on X, urging users who sent Bitcoin (BTC) from Taproot addresses using older versions of its Bitcoin app to update their software and move their funds.

“A general security hardening update released in November 2026, version 2.6.0 of the Bitcoin app, also closed this avenue,” Ledger told Cointelegraph. The company said that users do not need to generate new recovery phrases, as the vulnerability does not affect them.

Ledger said legacy, Native SegWit and nested SegWit accounts, as well as Taproot accounts that have only received Bitcoin, are not affected by the vulnerability.

The vulnerability stems from how older versions of Ledger’s Bitcoin app signed Taproot transactions, potentially allowing attackers to obtain users’ private keys from past transactions recorded on the blockchain. Developers found that repeatedly spending Bitcoin from the same Taproot address could expose its private key.

### Ledger’s November update made no mention of Taproot flaw

Ledger’s GitHub changelog dates version 2.6.0 of its Bitcoin app to Nov. 12 but makes no mention of the Taproot vulnerability or the need for affected users to move their funds.

In a follow-up statement to Cointelegraph, Ledger said the November update was a general security improvement rather than a response to a potential exploit.

“In this case, the improvement in the Bitcoin app version 2.6.0 was a general security hardening, rather than a response to any potential exploit,” Ledger said, adding that the update also closed the avenue to exploitation in Bitcoin Taproot.

Changelog for version 2.6.0 of Ledger’s Bitcoin app. Source: GitHub

The company did not respond to Cointelegraph’s questions about when it first became aware of the vulnerability or whether it advised affected users to move their funds in November.

Ledger also did not say whether it had confirmed any cases of users losing funds due to the vulnerability or whether it would consider compensating affected users.

...

### Galaxy identifies 1,211 BTC in potentially exposed addresses

Galaxy Research, the research division of digital asset company Galaxy, identified around 52,000 Taproot addresses holding 1,211 BTC that each signed at least 55 transaction inputs, the approximate threshold for potential exposure to the vulnerability.

The estimate covers Taproot addresses regardless of the signing device used, though Galaxy said the vulnerability is “almost certainly specific” to Ledger’s Bitcoin app rather than Bitcoin itself.

The researchers also identified 22 Taproot addresses that were emptied from Dec. 1 through Thursday in a manner consistent with reports of the vulnerability.

A combined 1.1 BTC was withdrawn from the addresses, with the funds remaining unmoved as of Friday, Galaxy said.</content>
</result>

<result id="3">
<title>CHANGELOG.md</title>
<url>https://github.com/LedgerHQ/app-bitcoin-new/blob/develop/CHANGELOG.md</url>
<content># CHANGELOG.md

- Branch: develop
- Repository: LedgerHQ/app-bitcoin

---

# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog,
and this project adheres to Semantic Versioning.

Dates are in `dd-mm-yyyy` format.

## [2.X.X] - XX-XX-XXXX

### Fixed

- Nano S+ and Nano X: fix truncated label for the clear-text primary spending path on taproot during registration.

## [2.6.0] - 12-11-2026

### Added

- Support for BIP-0322 (v2.0.0) generic signed messages: a PSBT carrying the `PSBT_GLOBAL_GENERIC_SIGNED_MESSAGE` global field (0x09) is now verified to have the exact BIP-322 *to_sign* structure and reviewed on-screen as a message signature (account, address and message), instead of being shown as a transaction with an `OP_RETURN` output and no fees. Proof-of-funds requests (additional inputs spending real coins of the account) are supported, with the total proven amount shown in the review. Works with any supported wallet policy, including multisig and miniscript.

### Changed

- MuSig2: the pubnonces no longer depend on the transaction, so they can be pre-generated before the transaction is known. See doc/musig.md.
- MuSig2 (breaking): as a consequence, at most one signing session can be pending for a given wallet policy; executing round 1 again for the same wallet policy discards the previous session, and round 2 with the old pubnonces fails. In order to allow software wallets to manage multiple simultaneous sessions for the same wallet policy, this version adds support for a `MUSIG2_SESSION_ID` proprietary PSBT field. See doc/musig.md for more info.
- MuSig2: up to 32 signing sessions can be pending (previously 8); when the storage is full, the oldest one is evicted.
- Wallet policies can now have up to 20 keys (previously 15).

### Fixed

- The transaction lock time is now determined as BIP-370 prescribes, from each input's `PSBT_IN_REQUIRED_TIME_LOCKTIME` / `PSBT_IN_REQUIRED_HEIGHT_LOCKTIME` together with `PSBT_GLOBAL_FALLBACK_LOCKTIME`, instead of always using the fallback verbatim. PSBTs not using the individual preferred locktime fields are unaffected, as they will keep depending on `PSBT_GLOBAL_FALLBACK_LOCKTIME` alone.</content>
</result>

<result id="4">
<title>Ledger confirms flaw in older Bitcoin app versions, urges affected Taproot users to move funds today | The Block</title>
<url>https://www.theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711</url>
<published_date>2026-12-11</published_date>
<content>"If you use Bitcoin Taproot (bc1p) and have sent bitcoin from an address using a Ledger Bitcoin app older than 2.6.0, treat the whole account as potentially at risk and move your

...

Ledger stressed that native SegWit addresses (starting bc1q), nested SegWit addresses (starting 3), legacy addresses (starting 1), and Taproot accounts that have only received bitcoin are not at risk. The firm said users' secret recovery phrases were also not affected.

A Ledger spokesperson told The Block that Bitcoin app version 2.6.0 introduced general security hardening rather than changes made in response to any potential exploit. The update added several defensive measures and "consequently also closed the avenue to exploitation in Bitcoin Taproot," the spokesperson said.

...

Ledger said further updates would follow via its official channels.

...

Galaxy Research estimated potential exposure at approximately 1,211 BTC, or 0.006% of supply, and offered free tracing for affected users. It identified roughly 52,000 addresses holding bitcoin where the same address had signed about 55 or more inputs before the fix, excluding exchanges and bridges, and including all signers, not just Ledger. Galaxy said the issue was almost certainly specific to Ledger's Bitcoin app and that no other signer had been implicated.

"So far we've found 22 Taproot addresses emptied Dec. 1-10 in a way that fits the reports. Each had signed 61+ inputs. Total: 1.1 BTC, and it has not moved since taken," the analysts said.</content>
</result>

<result id="5">
<title>Ledger Users Warned of Suspected Taproot Vulnerability</title>
<url>https://cointelegraph.com/news/outdated-ledger-users-warned-of-possible-bitcoin-taproot-security-flaw</url>
<published_date>2026-12-11</published_date>
<content>## Flaw in Taproot transaction signing

Bitcoin’s 2021 Taproot upgrade introduced addresses beginning with bc1p that can hold Bitcoin as well as assets such as Ordinals collectibles and Runes tokens.

Crypto developer Banteg said the flaw stems from how Ledger’s Bitcoin app signs Taproot transactions, potentially allowing attackers to work out a user’s private key from past transactions recorded on the Bitcoin blockchain.

Bitcoin developer Alex Hanley, who said he reproduced the flaw on a Ledger Nano S+ running version 2.4.6 of the Bitcoin app, said spending from the same Taproot address around 50 times could expose its private key.

Banteg said the flaw was fixed in version 2.6.0 of Ledger’s Bitcoin app.</content>
</result>