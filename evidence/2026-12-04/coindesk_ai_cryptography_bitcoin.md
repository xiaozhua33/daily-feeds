URL: https://www.coindesk.com/tech/2026/12/03/u-s-says-ai-discoveries-affect-cryptography-in-use-is-bitcoin-s-math-at-risk

Page image: https://cdn.sanity.io/images/s3y3vcno/production/acf831401ea851c7551eb13183b3f53d9be886a8-7146x4766.jpg?auto=format&fit=crop&crop=focalpoint&w=1200&h=675&q=75

Bitcoin (BTC) under pressure as U.S. issues AI cryptography warning. A deep dive

# The U.S. just issued a quantum security warning that could put bitcoin’s math to the test

## U.S. agencies say AI discoveries have exposed weaknesses in cryptography already in use, prompting eight tech giants to call for faster security upgrades. Here's what the warning means for Bitcoin and Ethereum, and why researchers disagree over the risks.

By Shaurya Malwa| Edited by Omkar Godbole

Updated Dec 3, 2026, 4:48 a.m. EST Published Dec 3, 2026, 2:28 a.m. EST

Enlarge image

Close

U.S. agencies, tech giants and Bitcoin's cryptography risk, explained. (Getty Images)

Summary

- The National Security Agency urged operators of sensitive government networks to adopt quantum-resistant safeguards faster after artificial intelligence companies privately reported findings affecting some cryptographic systems.
- Officials have not said which systems are affected, and there is no public evidence that the findings could be used to steal Bitcoin or Ethereum funds.
- If Bitcoin and Ethereum had to replace their digital signatures, both networks would need to change their transaction rules, and users could have to move their funds to newly protected wallets.

The U.S. government says American AI companies have made discoveries that weaken cryptography already in use, prompting an urgent push toward quantum-resistant security and raising questions about the math protecting Bitcoin and Ethereum wallets.

The National Security Agency (NSA) said Wednesday that AI companies had privately disclosed findings affecting the security of some existing cryptographic systems, telling operators of the government's most sensitive networks to speed up their move to newer, quantum-resistant technology.

Officials have not identified the discoveries, the companies behind them or the mathematical methods affected. A separate statement from three U.S. cybersecurity agencies said the findings did not pose an "immediate and widespread threat."

Still, tech giants Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed the government's call on Thursday, urging organizations to adopt newer security standards as quickly as possible.

While there is no public evidence that these discoveries allow anyone to steal bitcoin BTC$51,419.33 or ether ETH$1,635.83, the warnings have sparked debate among cryptographers over whether current wallet protections remain safe. 

If existing methods for approving transactions must be replaced, cryptocurrencies face a uniquely difficult transition—unlike a website operator updating software, Bitcoin and Ethereum would need to rewrite core network rules while forcing wallet providers and holders to adapt.

### What a break in cryptography could mean for bitcoin wallets

Anyone can look up a bitcoin balance on the blockchain, but what stops someone else from spending those coins is a secret number known as a private key.

A wallet uses that key to approve payments with a digital signature. The network then checks the signature using a related public key, without needing to know the secret itself.

The system works because calculating the private key from the public key is considered practically impossible with today's computers.

But if someone discovered a way to reverse that calculation quickly, they could sign transactions using another person's key and potentially move their coins. They wouldn't need to steal a password, access a phone, or trick the owner into approving anything.

Bitcoin and Ethereum use a mathematical method called elliptic curve cryptography, including a curve known as secp256k1, to protect their ordinary transaction signatures. Others, like Solana, use a different elliptic curve signature system called Ed25519.

Even Bitcoin's newer Taproot signatures depend on secp256k1. The network also uses SHA-256, a separate mathematical tool used in mining and other operations, but that wouldn't protect its existing signatures against an attack that defeated their underlying mathematics.

Different wallets expose their public keys in different ways. Some bitcoin addresses reveal them only when coins are spent, while others make them visible earlier. On Ethereum, a public key can be recovered from a transaction signature.

A sufficiently powerful quantum computer could eventually break these systems using a mathematical technique researchers already know. No publicly demonstrated quantum computer can do that against Bitcoin's keys today.

A discovery that made such an attack practical using ordinary computers would be a different problem altogether. Attackers would no longer need to wait for quantum hardware to improve.

The NSA has not said whether its warning concerns elliptic curves, another form of cryptography or a different kind of weakness.

### A warning that even cryptographers are reading differently

Internet infrastructure and cybersecurity company Cloudflare’s CEO, Matthew Prince, said his company received a private briefing.

"Yes, we were briefed on something. Yes, it’s a big deal," he wrote on X. Cloudflare is a global cloud network and security platform used to speed up, protect, and connect websites, APIs, applications, and corporate networks.

Prince said the briefing was separate from recently published Anthropic research on lattice cryptography, a different branch of mathematics used in newer security systems designed to resist quantum attacks.

The lack of technical detail has led researchers to draw different conclusions from the government's guidance.

Filippo Valsorda, a cryptography engineer and former security lead for the Go programming language, interpreted the NSA's advisory as a sign that widely used 256-bit elliptic-curve systems may already be broken or significantly weaker than expected.

That would be a serious development for cryptocurrency networks that rely on related mathematical methods, although the advisory does not establish that Bitcoin's particular curve has been compromised.

Adam Back, CEO of Bitcoin infrastructure company Blockstream, said the advisory showed nothing new. The NSA had already required a larger elliptic curve, called P-384, for certain national security connections in guidance published in 2022, he said.

The agency's preference for larger curves, in other words, is not new evidence that smaller ones have suddenly become unsafe.

Cloudflare's own cryptography researchers have also cautioned against treating Anthropic's recently published lattice research as a practical security break. Their Dec. 1 analysis said the proposed attacks would require vastly more computing power than currently available.

### Why Bitcoin and Ethereum would be harder to fix

Internet companies have already begun replacing vulnerable cryptography. Cloudflare said on Dec. 1 that 73% of human traffic reaching its network was protected by post-quantum encryption – methods designed to stay secure even against a future quantum computer.

The figure covers the encrypted link between a visitor's browser and a website, but not digital signatures that apps and websites use to prove who they are.

Bitcoin's problem runs deeper, however. The way a bitcoin wallet signs a payment is written into the network's rules, so changing it means changing the rules.

And as a fully decentralized system that takes almost everyone on board, updating the network is easier said than done. Developers have to agree on a new design, miners and the people running Bitcoin's software have to adopt it, and wallet makers have to support the new keys. Then every holder has to move their coins to an address protected by the new system.

Some coins will likely never make that trip. Bitcoin in wallets whose owners lost their keys can't be moved by anyone, developers included, so it would stay on the old, weaker system even after the network upgrades.

Ethereum has even more to replace. Beyond ordinary wallets, the validators that keep the network's transaction record in agreement sign their work with a separate kind of digital signature, and that one would need swapping out too.

Stablecoins and tokenized investment funds introduce another complication.

Their holders use wallet signatures to transfer tokens, but issuers often control separate keys that can create new tokens, freeze funds or change smart contracts. Those systems would also need to be reviewed and updated.

Crypto exchanges and custodians would have to change the technology they use to store and operate customers' keys, potentially including specialized hardware.

The NSA specifically warned that some cryptography built into hardware can be difficult to replace, leaving organizations facing the cost of new equipment rather than a simple software update.

#### Bitcoin Core developers promise quantum fix proposals by end of January 2027

#### CFTC proposes new protections for retail investors as it embraces prediction markets

#### Bitcoin slid on a cryptography warning that never said which systems were at risk