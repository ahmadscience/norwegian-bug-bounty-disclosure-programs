# Kvalitetskontroll / Data review

Nyeste kontroll står øverst. Eldre tall gjelder datoen de ble skrevet. Oppdaterte tall står i [oversikten](README.md).

The latest review comes first. Older figures apply to the date they were written. Current figures are in the [directory](README.md).

## 1. januar 2027 / 1 January 2027

We ran the discovery script on 1,479 organizations in Enhetsregisteret: companies with at least 200 employees and the whole public sector. It found a `security.txt` file for 264 of them, and 223 of those results were not matched to an entry here. After reading the contact details in each file, we added 92 entries. The data now holds 215 named entries: 192 active, 20 uncertain, 2 paused and 1 closed.

### Lagt til / Added

- **Published policy** · Nine entries: Laerdal Medical, Høyskolen Kristiania, Randstad Norge, Glencore Nikkelverk, Zeppelin Norge, Brilleland and Interoptik, Dressmann, Horten kommune and Statsforvalteren. The last two state a short policy in the contact file itself.
- **Contact only** · The other 83 publish a contact file but no policy page that we could confirm. They include Norges Bank, Stortinget, NSM, Statnett, Avinor, Posten Bring, Tolletaten and 19 organizations that use the shared health contact at Norsk Helsenett.
- **Indigo IKT** · Ten of the contact-only entries link to a shared policy at indigo-ikt.no. Our tools could not verify the certificate of that site, so we have not read the policy.

### Utløpte kontaktfiler / Expired contact files

The files for Gjensidige, NTNU, UiO, Vipps and Vy expired on 31 December 2026 and had not been renewed on 1 January. Gjensidige and NTNU have no separate policy page and are now uncertain. The other three have one and stay active.

Klarbok is also uncertain now. Its site did not respond on 1 January, either from our network or from GitHub.

### Ikke lagt til / Not added

- **Sitevision** · 73 results, mostly municipalities, list only `soc@sitevision.se`, the Swedish supplier of their website platform. That is the supplier's contact, not a channel published by the municipality.
- **Expired or undated by mistake** · Files that have expired and have no working policy page, including those for Politiet, Utdanningsdirektoratet, Sparebanken Norge, Berg-Hansen, Norwegian, Elvia, Mattilsynet and Stavanger kommune. Several expired in the last days of December and may be renewed.
- **Supplier or unusable contact** · Files that point only to a web agency, a private email address or a placeholder address, such as those for Nille, Riksteatret, Norges musikkhøgskole and Norsk Landbruksrådgiving.
- **Global websites** · Arm, CGI, DHL, GKN Aerospace, Meta, Microsoft, OneSubsea, Wacker, Wolt and Wärtsilä were matched through an international website with no separate Norwegian one.
- **Already covered** · Aftenposten, VG, Vipps MobilePay, Statkraft, Helse Stavanger and Voss herad.

## 28. desember 2026 / 28 December 2026

We added Sykehuset Telemark and Sunnaas sykehus. Both are named in Appendix A of the [shared policy for Helse Sør-Øst](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf), and both publish a contact file that is valid until 31 December 2030. The data now holds 123 named entries: 103 active, 17 uncertain, 2 paused and 1 closed.

## 27. desember 2026 / 27 December 2026

We requested every reporting page, source and `security.txt` file in the data and compared the responses with each entry. For HackerOne we read the public JSON for each page, which states whether an organization has claimed it and whether it accepts reports. After the review, the data holds 121 named entries: 101 active, 17 uncertain, 2 paused and 1 closed.

### Endret status / Changed status

| Oppføring / Entry | Funn / Finding |
|---|---|
| [Norsk Hydro](https://hackerone.com/norskhydroasa), [Telia](https://hackerone.com/teliasoneraab), [Nordea](https://hackerone.com/nordea) | Now uncertain. The Hydro and Telia pages are unclaimed. Nordea's is claimed but empty. None has a policy or contact, so we removed the unsupported Hall of Fame labels from Hydro and Nordea. |
| [Dagbladet](https://hackerone.com/dagbladet), [Nettavisen Sport](https://hackerone.com/nettavisen_sport) | Already uncertain. The pages are confirmed as unclaimed. |
| Telenor Group | Removed. The [HackerOne page](https://hackerone.com/telenor_group) is unclaimed and covers only `telenor.in` in India. Telenor Norge keeps its own entry. |
| [Gjensidige](https://www.gjensidige.no/.well-known/security.txt), [Handelsbanken](https://www.handelsbanken.se/.well-known/security.txt) | Moved to contact only. Their HackerOne pages are unclaimed, but both publish a security contact. |
| [Klarna](https://hackerone.com/klarna), [Northern.tech](https://hackerone.com/northerntechhq) | Paused. Klarna gives 11 January 2027 as the reopening date. Northern.tech has been public since November 2025. |
| [TIDAL](https://bugcrowd.com/engagements/tidal-bugbounty) | Closed. Bugcrowd states that the program will not reopen. |
| [Euronext Securities Oslo](https://www.euronext.com/en/post-trade/euronext-securities/oslo/about-us/vulnerability-reporting) | Uncertain. The policy page now redirects to a login form. |
| Promon, Motimate | The bounty entries are uncertain because no open source confirms them. We added their public policies, [Promon](https://promon.io/responsible-disclosure) and [Motimate](https://motimateapp.com/disclosure-policy.txt), as separate entries. |

### Rettet og lagt til / Corrected and added

- **Vend** has a [public policy](https://vend.com/responsible-disclosure-policy.txt) that also covers finn.no. It is now listed separately from the private program.
- **Hall of Fame** pages were found for [Nordnet](https://www.nordnet.se/security-disclosure/hall-of-fame), [Oslo kommune](https://www.oslo.kommune.no/security-acknowledgments/), [Universitetet i Oslo](https://www.uio.no/english/services/it/security/cert/hall-of-fame.html), [Valgdirektoratet](https://www.valg.no/.well-known/acknowledgements.txt), [Norkart](https://www.norkart.no/om-oss/trust-center) and [Voss herad](https://voss.herad.no/security/acknowledgments/).
- **security.txt** links were added for ITX Norge, Veisla Software, Postkodelotteriet, Swedbank, Clevo and Anvist. The dead link for Tryg was removed.
- **Terms** were updated from the source for Ardoq (launched in 2016), [SpareBank 1](https://sparebank1.dev/bounty), Oda and Adnuntius.

### Nye virksomheter / New organizations

The discovery script checked the websites of 50 of the largest employers in Enhetsregisteret and found 17 unlisted `security.txt` files. We read each file and added 16 entries.

- **Helse Sør-Øst** · Seven hospital trusts are named in Appendix A of the [shared policy](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf): Oslo universitetssykehus, Akershus universitetssykehus, Vestre Viken, Sykehuset Innlandet, Sørlandet sykehus, Sykehuset Østfold and Sykehuset i Vestfold. Their contact files link to an older address that returns 404, so we link to the current one.
- **Contact only** · Helse Bergen, St. Olavs hospital, Helse Stavanger, Universitetssykehuset Nord-Norge, Helse Møre og Romsdal, Nordlandssykehuset, NTNU and DNB publish a valid contact file. We found no separate policy for them. NTNU's file expires on 31 December 2026.
- **Bærum kommune** · The [contact file](https://www.baerum.kommune.no/.well-known/security.txt) includes a short policy and offers public credit for severe findings.
- **Stavanger kommune** · Not added. Its [contact file](https://www.stavanger.kommune.no/.well-known/security.txt) expired on 1 January 2024.

### Ikke bekreftet / Not verified

- Automated access was blocked for Bane NOR, Gelato, Kongsberg Gruppen, Nordic Semiconductor and the NBX page on Open Bug Bounty. Their entries are unchanged apart from the Bane NOR note.
- Private programs cannot be inspected without an invitation. Their entries rest on the linked public source.
- Firi's contact file expired on 25 December 2026. The files for Gjensidige, UiO, Vipps and Vy expire on 31 December 2026.

## 14. desember 2026 / 14 December 2026

**Kort oppsummert** · Vi sammenlignet alle 25 oppføringer i originalen med denne utgaven. 24 har en direkte motpart. Den siste er et privat Visma-program med en arkivert kilde. Vi fant ingen bekreftelse på at det fortsatt drives separat. Denne utgaven har 82 andre oppføringer. Av 103 navngitte oppføringer er 91 registrert som aktive, 11 har usikker status og én er på pause. Tre anonyme oppføringer holdes utenfor disse tallene.

**Summary** · We compared all 25 records in the original list with this edition. There are 24 direct matches and 82 additional records here. Of 103 named entries, 91 are listed as active, 11 have uncertain status and one is paused. Three anonymous records are counted separately. A working link alone cannot confirm a program’s terms, availability or eligibility.

### Nye kilder / New sources

Vi la til 15 oppføringer etter å ha lest virksomhetenes egne retningslinjer. [Xplora Technologies](https://static.myxplora.com/vdp/) kan gi pengedusør. De øvrige 14 beskriver hvordan man rapporterer sårbarheter. [Nettskjema](https://www.uio.no/tjenester/it/adm-app/nettskjema/mer-om/informasjonssikkerhet/responsible-disclosure.html) har egne vilkår og står derfor separat fra UiO-CERT.

[Gi Effektivt](https://gieffektivt.no/responsible-disclosure) og [ITX Norge](https://itxuc.com/vulnerability-disclosure-policy/) har egne lister over bidragsytere. [SAS](https://www.sasgroup.net/contact/vulnerability-disclosure-policy/) omtaler en mulig fremtidig liste. Vi fjernet derfor SAS fra Hall of Fame og oppdaterte rapporteringslenken i tråd med [selskapets kontaktfil](https://www.flysas.com/.well-known/security.txt).

Kildene er lenket i [oversikten](README.md). Utvalget omfatter også tjenester med egne norske retningslinjer. Vi har ikke kartlagt alle norske virksomheter.

### Sammenligning / Comparison

The comparison used [Roy Solberg’s data at baf7f37](https://github.com/roys/norske-bug-bounty-program/blob/baf7f372c8fc315ada830002eb80879c5eb4153e/programs.yaml) and [this fork before review](https://github.com/ahmadscience/norwegian-bug-bounty-disclosure-programs/blob/f200f3d/programs.yaml). We matched organization, unit, platform, visibility and type. For the three unnamed entries, we also used the launch month. Matching anonymous records cannot establish their identities.

- **Visma** · The original lists a private program using an [archived page](https://web.archive.org/web/20221203065247/https://www.visma.com/trust-centre/security/vasp-vcdm/operations/bug-bounty-and-responsible-disclosure/). [Visma’s current page](https://www.visma.com/trust-centre/responsible-disclosure) documents public bounty and disclosure channels. We kept those two and left the separate private listing unconfirmed. The previous interview link returned 404, so we removed the unsupported public launch date.
- **Firi and Sparebank 1** · The fork labels Firi’s source as `security.txt` and uses the bank’s www address. Both records correspond to entries in the original.
- **Oda** · The current [contact file](https://oda.com/.well-known/security.txt) describes an invitation-only program on YesWeHack. The contribution example previously pointed to an older platform.

### Kildekontroll / Selected source checks

| Oppføring / Entry | Endring / Finding |
|---|---|
| PostNord | [Posten Bring](https://www.postenbring.no/om-oss/merkevarer) owns the Bring brand. We removed the association with [PostNord’s disclosure policy](https://vdp.postnord.com/). |
| Helse Sør-Øst and Sykehuspartner | The [current policy](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf) covers both. It describes a letter of recognition and excludes monetary rewards. |
| TIDAL and Kantega SSO | [Bugcrowd lists TIDAL as paused](https://bugcrowd.com/engagements/tidal-bugbounty). The platform gives start dates for both TIDAL and [Kantega SSO](https://bugcrowd.com/engagements/kantega). |
| Rewards | [NBX](https://nbx.com/en/security) specifies bitcoin. [Whereby](https://whereby.com/information/security/vdp/) considers compensation individually. [AutoStore](https://www.autostoresystem.com/legal/vulnerability-disclosure-policy-responsible-research-guidelines) may give public credit but does not promise a Hall of Fame listing. |

### Første kontroll / First pass

The initial check of 216 distinct URLs returned 199 successful responses, 10 blocked or server error responses, two 404s, three TLS errors and two timeouts. After the first corrections, 201 of 215 URLs responded successfully. Eight returned access or server errors, and the six remaining failures belonged to entries marked uncertain. The strict check passes because it excludes known uncertain entries from its failure condition. We reviewed selected policies manually. We did not independently verify every reward, date or service covered.

### Ny kontroll / Second pass

Vi kontrollerte 14 usikre oppføringer og fem utløpte kontaktfiler. Tre kommuner inngikk i begge gruppene. Vi fant støtte for tre oppføringer i offisielle kilder. Alle fem kontaktfilene var fortsatt utløpt.

We rechecked 14 uncertain entries and five expired files across 16 organizations. Three municipalities appear in both groups. The findings below supersede the first pass.

#### Bekreftede oppføringer / Confirmed entries

- [Morgenbladet](https://www.morgenbladet.no/kontakt-oss) describes its bounty under “Sikkerhetsfeil og bug bounty”. Severity and report quality affect the reward. The page does not specify the form of payment.
- [Kahoot’s Trust Center](https://trust.kahoot.com/higher-education-enterprise-customers/) confirms an ongoing Intigriti bounty program. We retained the existing private classification. The page does not specify access or payment terms. The [public disclosure policy](https://kahoot.com/disclosure-policy.txt) is separate.
- [Gelato’s contact file](https://www.gelato.com/.well-known/security.txt) identifies a dedicated disclosure mailbox in a recently indexed copy. Direct automated access returned HTTP 403. The [Trust Centre](https://www.gelato.com/trust) also lists a general security contact.

#### Utløpte filer / Expired files

| Virksomhet / Organization | Utløpt / Expired | Vurdering / Assessment |
|---|---|---|
| [Søndre Land](https://www.sondre-land.kommune.no/.well-known/security.txt) | 2024-01-31 | The [canonical copy](https://sondre-land.kommune.no/.well-known/security.txt) also expired. Contact unconfirmed. |
| [Bergen](https://www.bergen.kommune.no/.well-known/security.txt) | 2024-10-24 | The policy is embedded in the expired file. Contact unconfirmed. |
| [reMarkable](https://remarkable.com/.well-known/security.txt) | 2025-08-01 | The former support link redirects to the [policy address](https://support.remarkable.com/s/article/Vulnerability-Disclosure-Policy) listed in the file. |
| [Vestland](https://www.vestlandfylke.no/.well-known/security.txt) | 2025-12-13 | The [county policy](https://www.vestlandfylke.no/security-policy) gives separate reporting instructions. |
| [Ringerike](https://www.ringerike.kommune.no/.well-known/security.txt) | 2026-10-13 | No replacement security contact confirmed. |

#### Fortsatt usikre / Still uncertain

In addition to the three municipalities above, eight entries remain uncertain.

- [Jobreg](https://www.jobreg.no/security.php?lang=en) describes a disclosure policy and conditional public credit in an indexed copy. Repeated direct requests timed out.
- [Bane NOR](https://www.banenor.no/.well-known/security.txt) returned an error message with HTTP 200. [Holtålen](https://holtalen.kommune.no/.well-known/security.txt) returned 404. [Trøndelag](https://trondelagfylke.no/.well-known/security.txt) returned 403.
- Infront’s Oslo Market Solutions page had an expired TLS certificate. Yara’s certificate did not match the policy domain. We could not verify replacement policies.
- The [Dagbladet](https://hackerone.com/dagbladet) and [Nettavisen Sport](https://hackerone.com/nettavisen_sport) listings did not establish current participation or terms.

For future reviews, use the [contribution guide](CONTRIBUTING.md). Check the current policy before relying on a reporting address or reward.
