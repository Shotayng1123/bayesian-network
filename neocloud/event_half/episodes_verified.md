# Verified bankruptcy episodes for the Nebius event half

Checked on 21 December 2026 by web search and page fetches. No market prices were looked up or calculated. Only `protocol.md` was read from this repository. The same data, with full notes and every source URL, is in `episodes_verified.json`.

## How the rules were read

- **Rule 2** is the only rule that needs judgement. I read it as: the company borrowed heavily to build physical infrastructure during a sector investment boom, and the filing came as that boom unwound. Where the assets, the funding or the timing do not fit, the verdict is "unclear" or "fails". No filing happens while its boom is still running, so "at the time" cannot be read literally.
- **Rule 3** is met on either debt or total liabilities, whichever a source gives. The column says which.
- **Rule 4** is met by any security traded in the US, including over-the-counter shares after a delisting and public bonds.
- "Qualifies" is yes only when all five rules are "meets".
- The fraud column is yes when fraud or an accounting misstatement came out around the filing.

## Part A: the 11 candidates

Nine qualify. Chesapeake is unclear on rule 2 and WeWork fails rule 2.

| Company | Filing date | Day | Size at filing (US$) | R1 | R2 | R3 | R4 | R5 | Qualifies | Fraud or misstatement |
|---|---|---|---|---|---|---|---|---|---|---|
| Enron | 2 Dec 2001 | Sunday | $31.2bn debt | meets | meets | meets | meets | meets | Yes | Yes |
| Global Crossing | 28 Jan 2002 | Monday | $12.4bn debt | meets | meets | meets | meets | meets | Yes | Yes (allegations) |
| NTL Incorporated | 8 May 2002 | Wednesday | $10.6bn debt | meets | meets | meets | meets | meets | Yes | No |
| Adelphia | 25 Jun 2002 | Tuesday | $18.6bn debt | meets | meets | meets | meets | meets | Yes | Yes |
| WorldCom | 21 Jul 2002 | Sunday | $41bn debt | meets | meets | meets | meets | meets | Yes | Yes |
| NRG Energy | 14 May 2003 | Wednesday | $11.6bn liabilities | meets | meets | meets | meets | meets | Yes | No |
| Mirant | 14 Jul 2003 | Monday | $11.4bn debt | meets | meets | meets | meets | meets | Yes | Yes (restatement) |
| Calpine | 20 Dec 2005 | Tuesday | $22.5bn debt | meets | meets | meets | meets | meets | Yes | No |
| SunEdison | 21 Apr 2016 | Thursday | $16.1bn liabilities | meets | meets | meets | meets | meets | Yes | No |
| Chesapeake Energy | 28 Jun 2020 | Sunday | $11.8bn debt | meets | unclear | meets | meets | meets | No | No |
| WeWork | 6 Nov 2023 | Monday | $18.66bn liabilities | meets | fails | meets | meets | meets | No | No |

### Reasons and caveats, company by company

**Enron**
- R1: Chapter 11 in the Southern District of New York, case 01-16034. Filed on a Sunday, so day 1 is Monday 3 December 2001.
- R2: pipelines, power plants and a broadband network built in the merchant-energy boom. Much of the business was trading, so the collapse was partly a counterparty run.
- R3: sources differ. $31.2bn debt (PBS, CorpWatch); $30.1bn liabilities (PBS); $31.1bn liabilities excluding off-balance-sheet deals (Oil & Gas Journal). Assets about $49.8bn to $50bn.
- R4: NYSE-listed until the exchange suspended it on 15 January 2002.
- Fraud: yes, revealed October to November 2001.
- Sources: https://www.pbs.org/newshour/economy/business-july-dec01-enron_12-03 , https://www.ogj.com/home/article/17220994/company-news-enrons-fall-sends-tremors-through-energy-industry , https://corpwatch.org/article/enron-pulling-plug-global-power-broker , https://www.nysb.uscourts.gov/node/1491

**Global Crossing**
- R1: Chapter 11 in the Southern District of New York, lead case 02-40188, with a parallel Bermuda proceeding.
- R3: sources differ. $12.4bn debt and $22.4bn assets (Benzinga, Information Age); $14.6bn liabilities and $25.5bn assets (CNN). Both are above $10bn.
- R4: NYSE-listed (GX); suspended the day of the filing.
- Fraud: a former finance vice-president alleged revenue inflation through capacity swaps, and the SEC opened a probe in February 2002. The protocol table has no flag for this.
- Sources: https://benzinga.com/z/19369738 , https://money.cnn.com/2002/01/28/companies/globalcrossing/ , https://mondovisione.com/news/nyse-suspends-trading-in-global-crossing-ltd-moves-to-remove-from-the-list-2011124 , https://www.internetnews.com/it-management/sec-opens-global-crossing-probe

**NTL Incorporated**
- R1: prearranged Chapter 11 on 8 May 2002 (company 8-K). The protocol had only "May 2002".
- R2: US holding company for UK and Irish cable networks, built and bought with debt.
- R3: $10.6bn is the debt the plan converted to equity. Total liabilities were not verified.
- R4: US-incorporated SEC registrant. At filing its shares were quoted on the OTC Bulletin Board (NTLD), no longer on an exchange.
- Sources: https://www.sec.gov/Archives/edgar/data/0000906347/000095017202000938/s368980.txt , https://www.sec.gov/Archives/edgar/data/0000906347/000095012303003641/y84940e10vk.htm

**Adelphia Communications**
- R1: 25 June 2002 per the company 8-K and the SEC litigation release. Wikipedia says 26 June.
- R3: $18.6bn debt and $24.4bn assets, from trade-press reports of the filing (CFO.com). The petition was not read.
- R4: Nasdaq delisted the stock on 3 June 2002; it traded over the counter at filing.
- Fraud: yes. $2.3bn of off-balance-sheet debt was disclosed on 27 March 2002.
- Overlap: WorldCom filed 26 calendar days later, inside 21 trading days, so the protocol's overlap rule merges the two into one episode dated 25 June 2002.
- Sources: https://www.sec.gov/Archives/edgar/data/796486/000103221002001040/0001032210-02-001040.txt , https://www.sec.gov/litigation/litreleases/2002/lr17627.htm , https://www.cfo.com/news/adelphia-claims-top-3-trillion/679265/

**WorldCom**
- R1: filed Sunday evening 21 July 2002, so day 1 is Monday 22 July 2002.
- R3: $41bn debt ($24bn in bonds) and $107bn assets as of 31 March 2002. Light Reading and the Lawrence Journal-World report "more than $65bn in liabilities"; I could not reconcile the two.
- R4: Nasdaq-listed (WCOM); delisted 30 July 2002.
- Fraud: yes. $3.8bn of misbooked expenses was disclosed on 25 June 2002.
- Sources: https://money.cnn.com/2002/07/19/news/worldcom_bankruptcy/ , https://www.dawn.com/news/49114 , https://www.lightreading.com/business-management/worldcom-files-for-bankruptcy , https://www.computerworld.com/article/1574847/nasdaq-delists-worldcom.html

**NRG Energy**
- R1: 14 May 2003 (company 10-K and press release). A GE press release says 15 May. The protocol had only "May 2003".
- R3: $11.6bn consolidated liabilities at 31 December 2002, including entities that did not file; assets $10.9bn. The plan eliminated about $5.2bn of corporate debt plus $1.3bn of other claims, so on corporate-level debt alone it is below $10bn.
- R4: NRG had no listed shares at filing. Xcel Energy (NYSE: XEL) owned 100% after buying back the public minority in 2002. "Meets" rests on NRG's rated public senior notes. If the rule needs listed equity, NRG fails.
- Sources: https://investors.nrg.com/node/10256 , https://www.sec.gov/Archives/edgar/data/0001013871/000095013404003612/c83399e10vk.htm , https://www.govinfo.gov/link/fr/68/47374

**Mirant**
- R1: first petitions on 14 July 2003, more on 15 July, Northern District of Texas. The protocol had only "July 2003".
- R3: $11.4bn consolidated debt and $20.57bn assets (AP, NGI). A later NGI article says about $8.6bn of debt at the start of the case; I could not reconcile this.
- R4: NYSE-listed (MIR); suspended 15 July 2003.
- Misstatement: accounting errors disclosed in August 2002, an SEC informal inquiry, and restated 2000-2001 accounts filed in spring 2003. No fraud charge. The protocol table has no flag for this.
- Sources: https://www.naturalgasintel.com/mirant-takes-plunge-into-bankruptcy/ , https://www.power-eng.com/2003/07/15/mirant-succumbs-to-bankruptcy/ , https://www.txnb.uscourts.gov/sites/txnb/files/opinions/2003-46590-Mirant_Corporation_12_9_2005.pdf , https://www.sec.gov/Archives/edgar/data/0001010775/000104746904012436/a2132966z10-k.htm

**Calpine**
- R1: 20 December 2005 (company 8-K), Southern District of New York. The protocol had only "December 2005".
- R2: the power-plant build-out ended in 2002, more than three years before the filing. Marked "meets" because the debt was the boom-era debt.
- R3: petition listed about $22.5bn debts and $26.6bn assets. Fox News reported $17bn of debt.
- R4: the NYSE suspended the stock (CPN) on 6 December 2005 for low price, so it traded over the counter at filing.
- Sources: https://www.sec.gov/Archives/edgar/data/0000916457/000091645705000107/i22305.txt , https://www.nbcnews.com/id/wbna10557167 , https://www.deseret.com/2005/12/22/19928995/calpine-s-fall-began-during-brightest-time , https://www.sec.gov/files/rules/delist/2006/1-12079_031406.pdf

**SunEdison**
- R1: 21 April 2016, Southern District of New York, case 16-10992.
- R3: $16.1bn liabilities and $20.7bn assets as of 30 September 2015 (Reuters via Fortune). Bloomberg calls the $16.1bn "debt".
- R4: NYSE-listed (SUNE); suspended the same day.
- Fraud: not flagged. The SEC and DOJ were investigating its liquidity disclosures, and the audit committee reported weak cash-forecasting controls but no substantial evidence of fraud.
- Sources: https://fortune.com/2016/04/21/sunedison-files-bankruptcy-protection/ , https://www.bloomberg.com/news/articles/2016-04-21/sunedison-files-for-bankruptcy-after-acquisition-binge-inabynk3 , https://fortune.com/2016/03/29/sunedison-sec-investigation/

**Chesapeake Energy**
- R1: filed Sunday 28 June 2020, Southern District of Texas, case 20-33233. Day 1 is Monday 29 June 2020.
- R2 unclear: debt-funded and capital-intensive, but wells and acreage are not infrastructure in the network or power-plant sense, the shale boom ended about six years earlier, and the trigger was the pandemic oil-price collapse.
- R3: $11.8bn debts and $16.2bn assets per court filings (E&E News); "nearly $12bn" (Law360). Funded debt was about $9bn.
- R4: NYSE-listed (CHK).
- Sources: https://www.eenews.net/articles/google-of-oil-and-gas-files-for-bankruptcy/ , https://fortune.com/2020/06/29/chesapeake-energy-bankruptcy/ , https://law360.com/articles/1287455

**WeWork**
- R1: 6 November 2023, District of New Jersey.
- R2 fails: it leased its sites rather than building them, was funded mainly by equity and leases rather than debt, and the co-working boom had ended four years earlier.
- R3: $18.66bn liabilities and $15.06bn assets as of 30 June 2023 (CoStar). Funded debt was only about $4.2bn (Orrick); the rest was mostly lease obligations.
- R4: NYSE-listed (WE).
- Sources: https://www.costar.com/article/2075463430/wework-company-credited-with-popularizing-coworking-space-files-for-bankruptcy , https://www.npr.org/2023/11/06/1209917988/wework-bankruptcy , https://www.orrick.com/en/Insights/2023/11/WeWork-Bankruptcy-The-Basics

### Protocol dates

No date in the protocol table was wrong. Four entries had only a month and now have a day: NTL 8 May 2002, NRG 14 May 2003, Mirant 14 July 2003, Calpine 20 December 2005. Three filings were on a Sunday (Enron, WorldCom, Chesapeake).

## Part B: other companies, 1 January 2001 to 21 December 2026

One other company meets all five rules as I read them: **Sunnova** (8 June 2025), and only narrowly on size. Four more are blocked by a single "unclear" verdict. Two of those filed last week, so their 21-day window cannot be measured yet.

| Company | Filing date | Day | Size at filing (US$) | R1 | R2 | R3 | R4 | R5 | Qualifies | What blocks it |
|---|---|---|---|---|---|---|---|---|---|---|
| Sunnova Energy International | 8 Jun 2025 | Sunday | $10.67bn liabilities | meets | meets | meets | meets | meets | Yes | Nothing; size is marginal |
| Brightspeed | 15 Dec 2026 | Tuesday | about $12bn debt | meets | meets | meets | unclear | meets | No | Private company; window not yet complete |
| Optimum Communications (ex Altice USA) | 16 Dec 2026 | Wednesday | $25.3bn debt | meets | unclear | meets | meets | meets | No | Buyout debt, not a boom build; window not yet complete |
| DISH DBS and DISH Wireless | 30 Jun 2026 | Tuesday | about $10bn debt | meets | unclear | meets | meets | meets | No | Subsidiary timing default ahead of an asset sale |
| Seadrill | 12 Sep 2017 | Tuesday | not verified ($10-50bn range) | meets | unclear | unclear | meets | meets | No | Oil and gas equipment; no point figure |
| Charter Communications | 27 Mar 2009 | Friday | $21.7bn debt | meets | unclear | meets | meets | meets | No | Filed in the 2009 credit crisis, eight years after its boom |
| Energy Future Holdings | 29 Apr 2014 | Tuesday | $35.1bn debt | meets | fails | meets | meets | meets | No | Buyout of an existing utility |
| PG&E (2019) | 29 Jan 2019 | Tuesday | $51.7bn debt | meets | fails | meets | meets | meets | No | Regulated utility; wildfire claims |
| Frontier Communications | 14 Apr 2020 | Tuesday | $17.5bn debt | meets | fails | meets | meets | meets | No | Legacy telephone lines; no boom |
| Intelsat | 13 May 2020 | Wednesday | $14.8bn debt | meets | fails | meets | meets | meets | No | Legacy buyout debt; no boom |
| Windstream | 25 Feb 2019 | Monday | not verified | meets | fails | unclear | meets | meets | No | Legacy telecom; court-ruling trigger |
| Peabody Energy | 13 Apr 2016 | Wednesday | $10.1bn debt | meets | fails | meets | meets | meets | No | Coal mining, not infrastructure |
| Linn Energy | 11 May 2016 | Wednesday | $8.3bn debt | meets | unclear | fails | meets | meets | No | Below $10bn |
| New Fortress Energy | 2026, no filing | n/a | $5.8bn debt | fails | meets | fails | meets | meets | No | UK restructuring plan, not a bankruptcy; below $10bn |

Sources for every row are in the JSON file. The main ones:

- **Sunnova**: https://www.bloomberg.com/news/articles/2025-06-09/sunnova-files-for-bankruptcy-amid-rooftop-solar-struggles , https://www.law360.com/bankruptcy-authority/articles/2350836 , https://www.sec.gov/Archives/edgar/data/1772695/000177269525000020/nova-20241231.htm
- **Brightspeed**: https://lightreading.com/broadband/brightspeed-files-chapter-11-with-2-5b-lifeline , https://news.bgov.com/bankruptcy-law/brightspeed-files-for-chapter-11-bankruptcy-in-texas-1 , https://bondoro.com/brightspeed-filing-alert/
- **Optimum**: https://www.sec.gov/Archives/edgar/data/0001702780/000121390026130300/ea031577601ex99-1.htm , https://stockanalysis.com/news/optimum-files-chapter-11-cuts-debt/ , https://finance.yahoo.com/media-advertising/articles/giant-cable-tv-internet-provider-220958475.html
- **DISH DBS**: https://www.lightreading.com/finance/dish-turns-to-chapter-11 , https://news.bloomberglaw.com/bankruptcy-law/echostar-unit-dish-files-for-bankruptcy-to-help-debt-repayment , https://www.law360.com/articles/2495857
- **Seadrill**: https://fortune.com/2017/09/13/seadrill-chapter-11-bankruptcy/ , https://www.worldoil.com/news/2017/9/13/seadrill-files-for-bankruptcy-in-effort-to-shrink-debt-burden

### Notes on the closest cases

**Sunnova.** Filed Sunday 8 June 2025 in the Southern District of Texas, so day 1 is Monday 9 June 2025. One source dates the filing 9 June. Total liabilities were $10.67bn at 31 December 2024 (10-K) and the petition gave a $10bn to $50bn range, but Law360 reports $8.9bn of debt and pv magazine $8.5bn. It meets rule 3 on total liabilities only. Its assets are rooftop solar systems financed by securitisations, not central infrastructure. NYSE-listed (NOVA).

**Brightspeed.** Connect Holding II LLC and 84 affiliates filed on 15 December 2026 in the Southern District of Texas, case 26-90841. Apollo affiliates own it and it has no listed shares. It has secured notes and term loans, but I did not verify that they trade in the US. Only four trading days have passed since the filing.

**Optimum.** Prepackaged Chapter 11 in the Southern District of Texas. Court records put the petition on Wednesday 16 December 2026; the company's press release went out at 00:13 on 17 December, and several outlets date the story 17 December. The news therefore reached the market after the close on the 16th. NYSE-listed (OPTU). It filed one day after Brightspeed, so the overlap rule would merge the two.

**DISH DBS.** Prepackaged filing on 30 June 2026 because a $20.25bn spectrum sale to AT&T had not closed before a $2bn note maturity on 1 July. The parent EchoStar (Nasdaq: SATS) did not file. Size is $9bn, $10bn or $14bn depending on the source.

### Below the size threshold but worth knowing

These are the same kind of company as the qualifying ones but had less than $10bn of debt. Dates are from SEC filings or contemporary press; sizes are from search summaries and were not checked further.

- Exodus Communications, an internet data-centre operator: 26 September 2001, about $4.4bn of debts (reports vary from $3bn to $4.4bn).
- Williams Communications Group, fibre: 22 April 2002, about $5.9bn of debt.
- XO Communications, fibre: 17 June 2002, pre-filing debt total not verified.
- Core Scientific, bitcoin mining and hosting, later an AI data-centre landlord: 21 December 2022, about $0.84bn of debt.
- Cyxtera Technologies, colocation data centres: 4 June 2023, size not verified.

## AI data-centre and neocloud companies, 2025-2026

**No AI data-centre or neocloud company has filed for bankruptcy in 2025 or 2026, and none has defaulted on a GPU-backed loan, as far as I could find.** A tracker page updated on 1 December 2026 says the same, and a law-firm article dated 19 November 2026 names no such filing.

The nearest events, all small:

| Event | Date | Size | What it is | Source |
|---|---|---|---|---|
| SOAR AI (formerly Volato) payment default on related-party bridge notes, later waived | 11 Sep 2026 | $6.3m | AI infrastructure developer; the only payment default found | https://www.amcompute.com/gpu-risk/defaults |
| Character.AI Chapter 11, Delaware | 12 Oct 2026 | $50m to $100m | Chatbot maker that buys compute; not an infrastructure company | https://www.amcompute.com/gpu-risk/defaults |
| Fermi: lender waived a lease covenant on an equipment loan | Oct 2026 | $25m in fees | AI campus developer; a waiver, not a default | https://www.amcompute.com/gpu-risk/defaults |
| Poolin Technology Chapter 11, New Jersey | Jul 2026 | about $173m | Bitcoin miner | https://www.amcompute.com/gpu-risk/defaults |
| NFN8 Group Chapter 11, Western District of Texas | 2 Feb 2026 | not stated | Bitcoin miner and host | https://www.amcompute.com/gpu-risk/defaults |
| Argo Blockchain UK restructuring plan | 10 Dec 2025 | about $40m of bonds | Bitcoin miner | https://www.amcompute.com/gpu-risk/defaults |

Market stress without default was also reported: CoreWeave's credit-default swaps near 1,100 basis points in October 2026, and Nscale pausing construction of a campus. Other reading: https://www.pszjlaw.com/powering-down-what-a-distressed-ai-data-center-might-look-like-in-chapter-11/ , https://computelaw.blog/deals/distressed-ai-data-centers-bankruptcy/

## Not verified

- No bankruptcy petition or court docket was read directly. Every size figure comes from press reports of the petition, a company press release or an SEC filing.
- Enron: which of $30.1bn, $31.1bn and $31.2bn is the petition figure.
- Global Crossing: the CNN page returned an error when fetched; the $14.6bn liabilities figure is from a search summary of it.
- WorldCom: the CNN page returned an error when fetched; the "more than $65bn in liabilities" figure was not reconciled with the $41bn debt.
- NTL: total liabilities at filing, and the date it left the NYSE.
- Adelphia: the $18.6bn figure is from trade press, not the petition. One summary of a CBS article gave a July date, which conflicts with the SEC documents and was ignored.
- NRG: that its bonds actively traded; SEC filings show rated public notes but no trading data.
- Mirant: the gap between $11.4bn and a later-reported $8.6bn of debt.
- Sunnova: the first-day declaration's own debt figure.
- Optimum: the case number (26-90925 or 26-90927) and the time of day of the petition.
- Brightspeed: whether its notes trade in the US, and its total liabilities.
- DISH DBS: total debt, and whether Dish TV and Sling TV entities are debtors.
- Seadrill: a point figure for debt or liabilities, and the name of its US exchange in 2017.
- Windstream: its liabilities at filing. Energy Future Holdings: the petition's total-liabilities figure.
- The SOAR AI, Character.AI, Fermi and bitcoin-miner items come from one tracker page that cites SEC filings and news outlets; those underlying documents were not read.
- The Part B search cannot prove that no other qualifying company exists. It covered the largest US filings by year for 2024 to 2026 and the well-known large infrastructure bankruptcies before that; a smaller or foreign filing with US-traded securities could have been missed.
