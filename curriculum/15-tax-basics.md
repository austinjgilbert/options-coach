# Lesson 15: Tax basics for US retail options traders

Not tax advice. Tax law and IRS forms change. Verify everything in this lesson with [IRS Publication 550](https://www.irs.gov/publications/p550) (Investment Income and Expenses) and the instructions for the forms you file, or with a tax professional. This lesson assumes a US individual who has **not** made a mark-to-market election under section 475. It does not cover state taxes.

The trades in this repository are paper trades. They are not reported on a tax return.

## Learning objectives

- Tell short-term capital gain or loss from long-term.
- Say what happens, for tax purposes, when an equity or ETF option expires, is closed, or is exercised or assigned.
- Apply the wash-sale idea to options without inventing a strike-width safe harbor.
- Separate section 1256 contracts (including cash-settled options on broad-based indexes such as SPX) from ETF options such as SPY, which do not get 60/40 treatment.
- Know which form receives the trade: Form 8949 and Schedule D for equity options, Form 6781 for section 1256 contracts, with Form 1099-B as the broker's report.

## Holding period: short-term and long-term

A capital asset held for **one year or less** produces short-term capital gain or loss. Held for **more than one year**, it produces long-term capital gain or loss. The holding period starts the day after you acquire the asset. Publication 550 is the reference, and the year's Schedule D instructions have the lines those categories land on. This lesson does not quote tax-rate brackets. Those change, and they are not the same as the 60/40 split described later, which is a statutory split of a section 1256 gain, not a tax rate.

Most listed equity options expire in well under a year, so a gain or loss on the option itself is usually short-term. A LEAPS you actually hold more than a year can be long-term if you sell it rather than exercise it. Exercising does not tack the option's holding period onto the stock. Publication 550's treatment is that stock acquired by exercising a call starts a new holding period the day after exercise.

Retail equity and ETF option results are capital, not ordinary income, under the default assumption of this lesson (you are not a dealer, and you have not elected section 475). A section 475 mark-to-market election is a different system. Do not mix the two.

## When a long equity or ETF option expires, is closed, or is exercised

"Equity or ETF option" here includes options on single stocks and on ETFs such as SPY. It does not include section 1256 index options, which are in their own section below.

**Closing sale.** You sell the option you bought. The gain or loss is proceeds minus what you paid (premium and commissions). It is short-term or long-term based on how long you held that option. Report it on Form 8949.

**Expiration.** The option expires unexercised. You have a capital loss equal to the premium you paid. The disposition date is the expiration date. The character follows the holding period of the option, which for a standard expiration is short-term.

**Exercise of a long call.** You are not treated as selling the option for a separate gain or loss. The premium is added to the basis of the shares you buy. Basis is the strike paid for the shares, plus the premium, plus commissions. The stock's holding period starts the day after exercise.

**Exercise of a long put.** You are treated as selling the shares you deliver. The premium reduces the amount realized on that sale. The character of the gain or loss follows the holding period of those shares, not a fresh clock on the put.

If a broker still prints a 1099-B line for an exercise, reconcile it so the premium is not deducted once on the option and again inside the stock's basis.

## When a short equity or ETF option expires, is closed, or is assigned

The account rules of this system forbid naked short options. The tax treatment still matters for the short leg of a spread, because that leg is a written option.

Publication 550's long-standing treatment of writers:

**Expiration.** If you wrote an option and it expires, the premium you received is **short-term** capital gain, recognized on the expiration date. It does not become long-term because the option was outstanding for a long time.

**Closing purchase.** You buy the same option back. The difference between the premium you received and what you pay to close is **short-term** capital gain or loss.

**A call you wrote is assigned.** The premium increases the amount realized on the sale of the underlying shares. You do not report a separate gain on the option. If the shares were covered, the character follows how long you held those shares. If assignment leaves you with a short stock position or an unexpected long stock position from a put, the stock side has its own holding period. Sort that out when it happens; do not leave the stock out of the return because the option "was the trade."

**A put you wrote is assigned.** You buy the shares. The premium reduces your basis in those shares. Basis is the strike you paid, minus the premium you had received. The holding period of the shares starts the day after you acquire them.

Early assignment does not create a special extra category. The same exercise and assignment rules apply on the date the exercise actually happens.

## Wash sales and options

Section 1091 disallows a loss on stock or securities when you acquire substantially identical stock or securities during the period that starts 30 days before the loss sale and ends 30 days after it. Publication 550 states that this includes acquiring a contract or option to buy substantially identical stock or securities, and that the wash-sale rules apply to losses from sales or trades of contracts and options to acquire or sell stock or securities.

Practical consequences, stated conservatively:

- A loss on shares can be washed by buying a call on the same shares inside the window.
- A loss on an option can be washed by a new option position that is substantially identical.
- Publication 550 does **not** publish a universal rule of the form "strikes this far apart are safe" or "a different expiration is always safe." Substantially identical is facts and circumstances. Do not invent a safe distance.
- The disallowed loss is not gone. It is generally added to the basis of the replacement position, and the holding period can tack. That basis adjustment is how the loss comes back later, if the replacement is in a taxable account.
- Buying the replacement inside an IRA can disallow the loss in the taxable account. Publication 550 covers acquiring substantially identical stock for an IRA. Do not assume the IRA receives a useful basis increase that gives the loss back. This is a common way people lose the loss permanently.
- A broker's Form 1099-B wash-sale flag is not the whole statute. It often misses activity in another account. You still have to apply the rule.

Section 1256 contracts are marked to market under section 1256 and are reported on Form 6781. Do not copy the equity wash-sale worksheet onto SPX, or onto another contract that actually is a section 1256 contract, without reading Publication 550's wash-sale chapter next to the section 1256 chapter. They are different regimes. Equity and ETF options, including SPY, stay in the wash-sale chapter.

## Section 1256: 60/40, and why SPY is not SPX

Section 1256 requires certain contracts to be treated as sold at fair market value on the last business day of the tax year (mark to market). Gain or loss, including that year-end mark, is **60% long-term and 40% short-term**, without regard to how long you held the contract. That split is the statute, not a description of the long-term and short-term rate brackets.

The contracts that matter for this curriculum are **nonequity options**. A listed option that is not an equity option falls in that group. Cash-settled options on a **broad-based** stock index are the usual example. **SPX** options (options on the S&P 500 index itself) are treated as section 1256 contracts. Other cash-settled options on broad-based indexes are in the same bucket when the contract is a nonequity option under section 1256. Read the contract specification if you are unsure. Fame of the ticker is not the test.

**SPY options are not in that bucket.** SPY is an ETF. An option on SPY is an option on ETF shares, which is an equity option, not a nonequity option. The same is true of other ETF options and of single-stock options. They do **not** get 60/40 treatment. They follow the equity-option rules above: short-term or long-term based on the holding period, exercise, and assignment rules, Form 8949, and the wash-sale rule.

Dealer equity options are a separate section 1256 category for dealers. A retail trader's SPY or single-stock option is not swept into 60/40 by that category.

Section 1256 gain or loss is reported on **Form 6781**, which applies the 60/40 split and sends the totals to Schedule D. Do not also list those contracts line by line on Form 8949. Double counting is a real error.

Cash settlement on an index option means there is no stock basis to adjust. That is another reason the SPX path and the SPY path do not look alike at tax time.

## Tax straddles are not the same word as a trading straddle

Section 1092 has loss-deferral rules for offsetting positions, which the statute calls a straddle. A vertical spread or an iron condor can be a tax straddle even though, in the playbook, "straddle" means a call and a put at the same strike. A loss on one leg can be deferred to the extent of unrecognized gain in the offsetting leg. Publication 550's straddle chapter is the source. There is a special rule for certain qualified covered calls. This lesson does not apply that exception to a live position. If you trade spreads, read that chapter before you assume every closed leg is deductible in the year the broker's cash figure went negative.

## Form 1099-B and Form 8949

The broker reports proceeds from option dispositions on **Form 1099-B**. That form is an information return. It is not a substitute for your own Form 8949 and Schedule D.

For equity and ETF options, each sale, expiration, or other disposition that belongs on Form 8949 is listed there, then totaled onto Schedule D. Use the short-term part or the long-term part, and the box for whether basis was reported to the IRS and whether you received a 1099-B. The form instructions for the year define those boxes. They move more often than the underlying statute, so check the current instructions rather than a remembered letter.

Columns you should be able to trace back to your own log:

- Description of the option (underlying, call or put, strike, expiry).
- Dates acquired and sold or expired.
- Proceeds. An expiration is often zero proceeds.
- Cost basis. For a long option you closed or that expired, this is the premium you paid. If the 1099-B basis is blank or wrong, you still report the correct basis and adjust, using the adjustment codes in the Form 8949 instructions.
- Wash-sale loss disallowed, when section 1091 applies.

Section 1256 activity is the exception already noted: the 1099-B may show aggregate section 1256 profit or loss (including the year-end mark on open contracts) for Form 6781, rather than a Form 8949 row per contract.

Keep the same records this paper system already requires for a different reason: timestamp, source, and the premium. A real account would add the 1099-B and the commission. Paper records are not sent to the IRS.

## Worked examples

These numbers are **hypothetical**. They are not quotes, and they have no market timestamp because they are not market prices.

**Hypothetical close.** You buy one XYZ call for a $2.00 premium ($200) and sell that same option 40 days later for a $3.50 premium ($350). The $150 difference is short-term capital gain if you held the option one year or less. It belongs on Form 8949 in the short-term section, assuming the 1099-B agrees.

**Hypothetical expiration.** That same long call expires unexercised. You have a $200 capital loss on the expiration date. It is short-term if you held the option one year or less. Proceeds are zero. Basis is the $200 premium.

**Hypothetical exercise.** You exercise an XYZ 50 call that you bought for a $2.00 premium. You do not report a separate gain or loss on the option. Your basis in the 100 shares is $5,000 of strike plus the $200 premium, before commissions. The stock's holding period starts the day after exercise.

**Hypothetical writer.** You sell a cash-secured put, receive a $1.50 premium, and the put expires. That $150 is short-term capital gain on the expiration date. If you are assigned instead, the $150 reduces your basis in the shares you were forced to buy. It is not also taxed as a separate gain on the premium.

**Hypothetical 60/40 versus SPY.** A $1,000 net profit for the year on SPX options that are section 1256 contracts is reported on Form 6781 as $600 long-term and $400 short-term, before any other adjustment Publication 550 requires. A $1,000 profit on SPY options is not split that way. It is an equity-option capital gain, short-term or long-term based on the holding period, on Form 8949.

## Outline of what this lesson deliberately does not do

1. It does not give tax rates, brackets, or net-investment-income thresholds.
2. It does not say a particular strike distance avoids a wash sale.
3. It does not treat SPY, QQQ, or any other ETF option as a section 1256 contract.
4. It does not apply the qualified-covered-call exception or a section 475 election.
5. It does not turn the paper ledger into a tax filing.
