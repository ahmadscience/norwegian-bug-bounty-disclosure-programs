# Norske bug bounty-programmer og ansvarlig rapportering av sårbarheter

Her finner du norske bug bounty-programmer, retningslinjer for ansvarlig rapportering (VDP og RDP) og `security.txt`-kontakter. Oversikten dekker private selskaper, kommuner og statlige virksomheter i Norge, og noen nordiske konsern med norsk virksomhet. Hver navngitte oppføring har lenke til en kilde.

**In English:** A directory of bug bounty programs, vulnerability disclosure policies and security contacts in Norway. See the [English guide](#english-guide).

[Offentlige programmer](#offentlige-programmer) · [Private programmer](#private-programmer) · [Ansvarlig rapportering](#ansvarlig-rapportering) · [Kun kontaktinformasjon](#kun-kontaktinformasjon) · [Hall of Fame](#hall-of-fame) · [Bidra](#bidra)

## Slik melder du fra om en sårbarhet

1. Finn virksomheten i tabellene under, og åpne lenken i kolonnen **Rapportering**.
2. Les vilkårene før du tester. Verken denne oversikten eller en [`security.txt`](https://www.rfc-editor.org/rfc/rfc9116#section-5.5) gir tillatelse til å teste.
3. Send rapporten gjennom kanalen virksomheten oppgir. Beskriv hva du fant, og hvordan feilen kan gjenskapes.
4. Står ikke virksomheten her? Se etter `/.well-known/security.txt` på nettstedet deres.

| Begrep | Betydning |
|---|---|
| Bug bounty | Et program som kan betale dusør for gyldige sårbarhetsrapporter. Offentlige programmer er åpne for alle. Private krever invitasjon. |
| VDP og RDP | Retningslinjer for å melde fra om sårbarheter (vulnerability disclosure policy og responsible disclosure policy). De lover normalt ikke betaling. |
| `security.txt` | En fil med sikkerhetskontakten til et nettsted, beskrevet i [RFC 9116](https://datatracker.ietf.org/doc/html/rfc9116). |

<!-- programs:start -->
**123 navngitte oppføringer** · 103 aktive · 17 med usikker status · 2 på pause · 1 stengt · Sist oppdatert 2026-12-28

💰 Pengedusør · 🏆 Offentlig anerkjennelse · 👕 Profilartikler · ⚠️ Usikker status · ⏸️ På pause · 🔴 Stengt

## Offentlige programmer

Aktive programmer med pengedusør · **7**

|Virksomhet|Rapportering|Dusør|Merknad og kilde|
|---|---|---|---|
|[DN](https://www.dn.no)|[Retningslinjer](https://www.dn.no/kundeservice/faq/vilkar-og-personvern/bug-bounty)|💰 Penger|Dagens Næringsliv. Dusør etter alvorlighetsgrad, rapporter til sikkerhet@dn.no.|
|[Dune Analytics](https://dune.com)|[Retningslinjer](https://docs.dune.com/web-app/bug-bounty)|💰 Penger|Norsk-grunnlagt, nå internasjonalt selskap.|
|[Kantega](https://www.kantega.no) - Kantega SSO|[Bugcrowd](https://bugcrowd.com/engagements/kantega)<br>[security.txt](https://www.kantega.no/.well-known/security.txt)|💰 Penger|Dekker SSO-produktet, ikke nødvendigvis hele kantega.no.<br>Lansert sep. 2020|
|[Klarna](https://www.klarna.com)<br>⏸️ På pause|[HackerOne](https://hackerone.com/klarna/policy_scopes)|💰 Penger|Nordisk fintech med virksomhet i Norge. Tar ikke imot rapporter før 11. januar 2027.|
|[Morgenbladet](https://morgenbladet.no)|[Retningslinjer](https://www.morgenbladet.no/kontakt-oss)|Ukjent|Se «Sikkerhetsfeil og bug bounty». Eventuell belønning avhenger av alvorlighetsgrad og rapportens detaljnivå.|
|[NBX](https://nbx.com)|[Open Bug Bounty](https://openbugbounty.org/bugbounty/nbxsec/)<br>[security.txt](https://app.nbx.com/.well-known/security.txt)|💰 Penger<br>🏆 Hall of Fame|Dusør utbetales i bitcoin.<br>[NBX](https://nbx.com/en/security)|
|[Northern.tech](https://northern.tech)<br>⏸️ På pause|[HackerOne](https://hackerone.com/northerntechhq)<br>[security.txt](https://northern.tech/security.txt)|💰 Penger|Offentlig på HackerOne siden november 2025. Tar ikke imot rapporter nå.<br>Lansert nov. 2025|
|[Opera Software](https://www.opera.com)|[Bugcrowd](https://bugcrowd.com/opera)<br>[security.txt](https://opera.com/.well-known/security.txt)|💰 Penger|Lansert senest 2018 · [Opera](https://security.opera.com/en/bug-bounty/)|
|~~[TIDAL](https://tidal.com)~~<br>🔴 Stengt|[Bugcrowd](https://bugcrowd.com/engagements/tidal-bugbounty)<br>[security.txt](https://tidal.com/.well-known/security.txt)|💰 Penger|Bugcrowd oppgir at programmet ikke åpner igjen.<br>Lansert juli 2022|
|[Visma](https://visma.no)|[Intigriti](https://app.intigriti.com/researcher/programs/visma/visma)|💰 Penger|[Visma](https://www.visma.com/trust-centre/responsible-disclosure)|
|[Xplora Technologies](https://xplora.no)|[Retningslinjer](https://static.myxplora.com/vdp/)|💰 Penger|Xplora vurderer hver rapport og kan gi dusør i euro.|

## Private programmer

Deltakelse krever invitasjon fra virksomheten eller plattformen.

|Virksomhet|Rapportering|Dusør|Merknad og kilde|
|---|---|---|---|
|[Ardoq](https://ardoq.com)|HackerOne|💰 Penger|Lansert 2016 · [Ardoq](https://www.ardoq.com/blog/bug-bounty-hackerone)|
|[Firi](https://firi.com)|[HackerOne](https://hackerone.com/firi_as)<br>[security.txt](https://firi.com/.well-known/security.txt)|💰 Penger|security.txt utløp 2026-12-25.<br>Lansert okt. 2024|
|[Kahoot](https://kahoot.com)|Intigriti<br>[security.txt](https://kahoot.com/.well-known/security.txt)|Ukjent|Kahoot bekrefter programmet. Opptakskrav og dusør er ikke oppgitt.<br>[Kahoot! Trust Center](https://trust.kahoot.com/higher-education-enterprise-customers/)|
|[Kahoot](https://kahoot.com) - [Motimate](https://motimateapp.com)<br>⚠️ Usikker|Intigriti<br>[security.txt](https://motimateapp.com/.well-known/security.txt)|💰 Penger (ubekreftet)|Facebook-kilden krever innlogging, og programmet er ikke bekreftet andre steder.<br>[Facebook](https://business.facebook.com/motimateapp/photos/a.1702293843419477/3049907031991478/)|
|[Nordic Semiconductor](https://www.nordicsemi.com)|YesWeHack|💰 Penger|Startet på HackerOne i 2021, nå på YesWeHack. Kontakt YesWeHack for invitasjon.<br>Lansert jan. 2021 · [Nordic Semiconductor](https://www.nordicsemi.com/Products/Technologies/Security/Vulnerability-Disclosure)|
|[Oda](https://oda.com)|YesWeHack<br>[security.txt](https://oda.com/.well-known/security.txt)|💰 Penger|Opptil 3000 euro. Be om invitasjon via security@oda.com.<br>Lansert apr. 2022|
|[Promon](https://promon.io)<br>⚠️ Usikker|[security.txt](https://promon.io/.well-known/security.txt)|Ukjent|Promons åpne sider bekrefter ikke lenger et dusørprogram.<br>[Promon Trust Center](https://trust.promon.io/)|
|[Schibsted](https://schibsted.com)|Bugcrowd<br>[security.txt](https://schibsted.com/.well-known/security.txt)|💰 Penger|Dekker flere Schibsted-merkevarer, bl.a. Aftenposten og VG.<br>[security.txt](https://vg.no/.well-known/security.txt)|
|[Signicat](https://www.signicat.com)|Intigriti<br>[security.txt](https://www.signicat.com/.well-known/security.txt)|💰 Penger|[Intigriti](https://app.intigriti.com/programs/signicat/signicatresponsibledisclosure/detail)|
|[SpareBank 1](https://www.sparebank1.no)|[Intigriti](https://sparebank1.dev/bounty)<br>[security.txt](https://www.sparebank1.no/.well-known/security.txt)|💰 Penger|Opptil 10 000 euro. Send Intigriti-brukernavnet til bugbounty@sparebank1.no for invitasjon.<br>Lansert nov. 2021 · [kode24](https://www.kode24.no/artikkel/slik-blir-du-dusorjeger-for-sparebank-1/76160552)|
|[Storebrand](https://www.storebrand.no)|Intigriti<br>[security.txt](https://www.storebrand.no/.well-known/security.txt)|💰 Penger|Lansert feb. 2025 · [BankShift](https://www.bankshift.no/teknologi/storebrand-apne-om-angrep-i-egne-systemer-noen-hadde-tatt-over-koden-som-andre-hadde-laget/457471)|
|[Vend](https://vend.com) - [FINN.no](https://finn.no)|HackerOne<br>[security.txt](https://finn.no/.well-known/security.txt)|💰 Penger|Tidligere del av Schibsted/Adevinta, nå eget selskap.<br>Lansert sep. 2019 · [Medium](https://medium.com/finn-no/one-year-with-a-private-bug-bounty-program-f928a57ad026)|

I tillegg er 3 private oppføringer uten navn utelatt fra tabellen og statistikken.

## Ansvarlig rapportering

Virksomheter med publiserte retningslinjer for å melde fra om sårbarheter (VDP eller RDP), uten fast pengedusør.

|Virksomhet|Rapportering|Dusør|Merknad og kilde|
|---|---|---|---|
|[Adnuntius](https://adnuntius.com)|[Retningslinjer](https://adnuntius.com/responsible-disclosure)|Ingen oppgitt|Kan gi pengebelønning etter eget skjønn.|
|[Akershus universitetssykehus](https://www.ahus.no)|[security.txt](https://www.ahus.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Anvist](https://anvist.no)|[Retningslinjer](https://anvist.no/sikkerhet)<br>[security.txt](https://anvist.no/.well-known/security.txt)|Ingen oppgitt|Kan kreditere innmelderen etter retting.|
|[AutoStore](https://www.autostoresystem.com)|[Retningslinjer](https://www.autostoresystem.com/legal/vulnerability-disclosure-policy-responsible-research-guidelines)|Ingen oppgitt|Ingen dusør. Offentlig anerkjennelse vurderes individuelt.|
|[Bergen kommune](https://www.bergen.kommune.no)<br>⚠️ Usikker|[security.txt](https://www.bergen.kommune.no/.well-known/security.txt)|Ingen oppgitt|security.txt utløp 2024-10-24. Bekreft kontaktinformasjonen med kommunen.|
|[Bærum kommune](https://www.baerum.kommune.no)|[security.txt](https://www.baerum.kommune.no/.well-known/security.txt)|🏆 Hall of Fame|Kortfattet policy i security.txt. Kan gi offentlig anerkjennelse for alvorlige funn.|
|[Clevo](https://clevo.no)|[Retningslinjer](https://clevo.no/ansvarlig-varsling)<br>[security.txt](https://clevo.no/.well-known/security.txt)|Ingen oppgitt|Kan gi offentlig anerkjennelse etter ønske.|
|[Cognite](https://www.cognite.com)|[Retningslinjer](https://docs.cognite.com/cdf/trust/vulnerability-disclosure-policy)<br>[security.txt](https://www.cognite.com/.well-known/security.txt)|Ingen oppgitt||
|[Dagbladet](https://www.dagbladet.no)<br>⚠️ Usikker|[HackerOne](https://hackerone.com/dagbladet)|Ingen oppgitt|HackerOne-siden er ikke bekreftet av virksomheten og mangler vilkår.|
|[Danske Bank](https://danskebank.com)|[Retningslinjer](https://danskebank.com/responsible-disclosure)|Ingen oppgitt|Nordisk konsern, dekker Danske Bank Norge.|
|[Digdir](https://www.digdir.no)|[Retningslinjer](https://www.digdir.no/digdir/responsible-disclosure-policy/6386)<br>[security.txt](https://www.digdir.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Equinor](https://www.equinor.com)|[Retningslinjer](https://www.equinor.com/about-us/csirt)<br>[security.txt](https://www.equinor.com/.well-known/security.txt)|Ingen oppgitt||
|[Euronext Securities Oslo](https://www.euronext.com)<br>⚠️ Usikker|[Retningslinjer](https://www.euronext.com/en/post-trade/euronext-securities/oslo/about-us/vulnerability-reporting)|Ingen oppgitt|Tidligere Verdipapirsentralen, forkortet VPS. Policysiden krever nå innlogging.|
|[Finago](https://finago.no)|[Retningslinjer](https://finago.no/trust-center/sikkerhet)|Ingen oppgitt|Se avsnittet om rapportering av sårbarheter.|
|[Gi Effektivt](https://gieffektivt.no)|[Retningslinjer](https://gieffektivt.no/responsible-disclosure)|🏆 Hall of Fame|Offentlig anerkjennelse, ingen pengedusør.|
|[Helse Sør-Øst](https://helse-sorost.no)|[security.txt](https://helse-sorost.no/.well-known/security.txt)|Ingen oppgitt|Samme policy som Sykehuspartner.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Horde](https://horde.no)|[Retningslinjer](https://horde.no/responsible-disclosure/)<br>[security.txt](https://horde.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Infront](https://oslomarketsolutions.no) - Oslo Market Solutions<br>⚠️ Usikker|[Retningslinjer](https://oslomarketsolutions.no/en/responsibledisclosure/)|Ingen oppgitt|Kunne ikke bekrefte policysiden på grunn av et utløpt TLS-sertifikat.|
|[ITX Norge](https://itxuc.com)|[Retningslinjer](https://itxuc.com/vulnerability-disclosure-policy/)<br>[security.txt](https://itxuc.com/.well-known/security.txt)|🏆 Hall of Fame|Offentlig anerkjennelse, ingen pengedusør.|
|[Jobreg](https://jobreg.no)<br>⚠️ Usikker|[Retningslinjer](https://www.jobreg.no/security.php?lang=en)|🏆 Hall of Fame (ubekreftet)|Retningslinjene er publisert, men siden svarte ikke ved ny kontroll.|
|[Jotron](https://www.jotron.com)|[Retningslinjer](https://www.jotron.com/about-us/security-and-safety/responsible-disclosure-policy)<br>[security.txt](https://www.jotron.com/.well-known/security.txt)|Ingen oppgitt||
|[JustisCERT](https://www.justiscert.no)|[Retningslinjer](https://www.justiscert.no/rapportering-av-sarbarheter)<br>[security.txt](https://www.justiscert.no/.well-known/security.txt)|Ingen oppgitt|CERT for justissektoren, bl.a. politiet og domstolene.|
|[Kahoot](https://kahoot.com)|[Retningslinjer](https://kahoot.com/disclosure-policy.txt)<br>[security.txt](https://kahoot.com/.well-known/security.txt)|Ingen oppgitt||
|[Kahoot](https://kahoot.com) - [Motimate](https://motimateapp.com)|[Retningslinjer](https://motimateapp.com/disclosure-policy.txt)<br>[security.txt](https://motimateapp.com/.well-known/security.txt)|Ingen oppgitt||
|[Kartverket](https://www.kartverket.no)|[Retningslinjer](https://vdp.kartverket.no/responsible-disclosure-policy.txt)<br>[security.txt](https://www.kartverket.no/.well-known/security.txt)|🏆 Hall of Fame|Dekker alle underdomener av kartverket.no og geonorge.no.|
|[Klarbok](https://klarbok.no)|[Retningslinjer](https://klarbok.no/sikkerhet.html)|Ingen oppgitt|Se punkt 10 om ansvarlig rapportering.|
|[KLP](https://www.klp.no)|[Retningslinjer](https://www.klp.no/om-klp/personvern/slik-sikrer-vi-din-informasjon)<br>[security.txt](https://www.klp.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: sikkerhet@klp.no, PGP foretrekkes.|
|[Kravklar](https://kravklar.no)|[Retningslinjer](https://kravklar.no/security)<br>[security.txt](https://kravklar.no/.well-known/security.txt)|Ingen oppgitt|Se «Sårbarhetsrapportering».|
|[NBIM](https://www.nbim.no)|[Retningslinjer](https://www.nbim.no/en/responsible-disclosure-policy/)<br>[security.txt](https://www.nbim.no/.well-known/security.txt)|🏆 Hall of Fame|Forvalter Statens pensjonsfond utland, kjent som Oljefondet.|
|[Nettavisen](https://www.nettavisen.no) - Nettavisen Sport<br>⚠️ Usikker|[HackerOne](https://hackerone.com/nettavisen_sport)|Ingen oppgitt|HackerOne-siden er ikke bekreftet av virksomheten og mangler vilkår.|
|[nimly](https://nimly.no)|[Retningslinjer](https://nimly.no/rapportering-av-sarbarheter/)|Ingen oppgitt|For sårbarheter i produkter og tjenester fra nimly.|
|[Nordea](https://www.nordea.com)<br>⚠️ Usikker|[HackerOne](https://hackerone.com/nordea)|Ingen oppgitt|HackerOne-siden mangler vilkår, omfang og kontaktinformasjon.|
|[Nordic Semiconductor](https://www.nordicsemi.com)|[Retningslinjer](https://www.nordicsemi.com/Products/Technologies/Security/Vulnerability-Disclosure)|Ingen oppgitt||
|[Nordnet](https://www.nordnet.no)|[Retningslinjer](https://www.nordnet.se/security-disclosure)<br>[security.txt](https://www.nordnet.no/.well-known/security.txt)|🏆 Hall of Fame|Nordisk plattform, ikke bekreftet Norge-spesifikk side.|
|[NorgesGruppen](https://www.norgesgruppen.no)|[Retningslinjer](https://www.norgesgruppen.no/cybersikkerhet/)|Ingen oppgitt||
|[Norsk Helsenett](https://www.nhn.no) - [Helsenorge](https://www.helsenorge.no)|[Retningslinjer](https://www.nhn.no/.well-known/vulnerability-disclosure.html)<br>[security.txt](https://www.nhn.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Norsk Hydro](https://www.hydro.com)<br>⚠️ Usikker|[HackerOne](https://hackerone.com/norskhydroasa)|Ingen oppgitt|HackerOne-siden er ikke bekreftet av virksomheten og mangler vilkår.|
|[NRK](https://nrk.no)|[Retningslinjer](https://info.nrk.no/responsible-disclosure-policy/)<br>[security.txt](https://nrk.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Oslo kommune](https://www.oslo.kommune.no)|[Retningslinjer](https://www.oslo.kommune.no/security-policy/)<br>[security.txt](https://www.oslo.kommune.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Oslo universitetssykehus](https://www.oslo-universitetssykehus.no)|[security.txt](https://www.oslo-universitetssykehus.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Postkodelotteriet](https://www.postkodelotteriet.no)|[Intigriti](https://app.intigriti.com/programs/postcodelotterygroup/postcodelotterygroupvdp/detail)<br>[security.txt](https://www.postkodelotteriet.no/.well-known/security.txt)|Ingen oppgitt|Rapporter via konsernets program. Ingen pengedusør.<br>[Postkodelotteriet](https://www.postkodelotteriet.no/ovrigt/responsible-disclosure.html)|
|[PostNord](https://www.postnord.com)|[YesWeHack](https://vdp.postnord.com/)<br>[security.txt](https://www.postnord.com/.well-known/security.txt)|🏆 Hall of Fame||
|[Preppio](https://www.preppio.com)|[Retningslinjer](https://www.preppio.com/vulnerability-disclosure-program)|Ingen oppgitt|Eventuell belønning vurderes individuelt.|
|[Promon](https://promon.io)|[Retningslinjer](https://promon.io/responsible-disclosure)<br>[security.txt](https://promon.io/.well-known/security.txt)|Ingen oppgitt||
|[reMarkable](https://remarkable.com)|[Retningslinjer](https://support.remarkable.com/s/article/Vulnerability-Disclosure-Policy)<br>[security.txt](https://remarkable.com/.well-known/security.txt)|🏆 Hall of Fame|security.txt utløp 2025-08-01. Bruk policysiden.|
|[SAS](https://www.flysas.com)|[Retningslinjer](https://www.sasgroup.net/contact/vulnerability-disclosure-policy/)<br>[security.txt](https://www.flysas.com/.well-known/security.txt)|Ingen oppgitt|Ingen dusør. SAS kan gi anerkjennelse etter en individuell vurdering.|
|[Signicat](https://www.signicat.com)|[Intigriti](https://app.intigriti.com/programs/signicat/signicatresponsibledisclosure/detail)<br>[security.txt](https://www.signicat.com/.well-known/security.txt)|🏆 Hall of Fame||
|[Storebrand](https://www.storebrand.no)|[Intigriti](https://app.intigriti.com/programs/spp-storebrand/storebrand-rd/detail)<br>[security.txt](https://www.storebrand.no/.well-known/security.txt)|Ingen oppgitt|Lansert jan. 2026|
|[Sunnaas sykehus](https://www.sunnaas.no)|[security.txt](https://www.sunnaas.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Swedbank](https://www.swedbank.no)|[Retningslinjer](https://www.swedbank.no/kontakt-oss/har-du-funnet-et-sikkerhetshull.html)<br>[security.txt](https://www.swedbank.no/.well-known/security.txt)|Ingen oppgitt|Norsk rapporteringsside. Banken anbefaler PGP.|
|[Sykehuset i Vestfold](https://www.siv.no)|[security.txt](https://www.siv.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Sykehuset Innlandet](https://www.sykehuset-innlandet.no)|[security.txt](https://www.sykehuset-innlandet.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Sykehuset Telemark](https://www.sthf.no)|[security.txt](https://www.sthf.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Sykehuset Østfold](https://www.sykehuset-ostfold.no)|[security.txt](https://www.sykehuset-ostfold.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Sykehuspartner](https://www.sykehuspartner.no)|[Retningslinjer](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)<br>[security.txt](https://www.sykehuspartner.no/.well-known/security.txt)|Ingen oppgitt|Felles policy for Helse Sør-Øst. Takkebrev, ingen pengedusør.|
|[Sørlandet sykehus](https://www.sshf.no)|[security.txt](https://www.sshf.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Tally](https://www.tally.no)|[Retningslinjer](https://www.tally.no/sikkerhet)|Ingen oppgitt|Se «Ansvarlig rapportering av sårbarheter».|
|[Telia](https://www.telia.no)<br>⚠️ Usikker|[HackerOne](https://hackerone.com/teliasoneraab)|Ingen oppgitt|HackerOne-siden er ikke bekreftet av virksomheten og mangler vilkår.|
|[Tryg Forsikring](https://www.tryg.no)|[Retningslinjer](https://tryg.com/en/responsible-disclosure)|Ingen oppgitt|Nordisk konsern, dekker Tryg Norge. Kontakt: irt@tryg.com.|
|[TV 2](https://www.tv2.no)|[Retningslinjer](https://info.tv2.no/info/artikkel/responsible-disclosure-policy)<br>[security.txt](https://www.tv2.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Universitetet i Oslo](https://www.uio.no)|[Retningslinjer](https://www.uio.no/english/services/it/security/cert/vulnerability-disclosure-policy.html)<br>[security.txt](https://www.uio.no/.well-known/security.txt)|🏆 Hall of Fame|Drives av UiO-CERT.|
|[Universitetet i Oslo](https://www.uio.no) - Nettskjema|[Retningslinjer](https://www.uio.no/tjenester/it/adm-app/nettskjema/mer-om/informasjonssikkerhet/responsible-disclosure.html)|Ingen oppgitt|Egne retningslinjer for Nettskjema. Ingen dusørordning.|
|[Veisla Software](https://veislasoftware.no)|[Retningslinjer](https://veislasoftware.no/no/disclosure)<br>[security.txt](https://veislasoftware.no/.well-known/security.txt)|Ingen oppgitt|Gjelder Veisla. Ingen betalt dusørordning.|
|[Vend](https://vend.com)|[Retningslinjer](https://vend.com/responsible-disclosure-policy.txt)<br>[security.txt](https://vend.com/.well-known/security.txt)|🏆 Hall of Fame|Dekker også finn.no. Ingen pengedusør.|
|[Vestland fylkeskommune](https://www.vestlandfylke.no)|[Retningslinjer](https://www.vestlandfylke.no/security-policy)<br>[security.txt](https://www.vestlandfylke.no/.well-known/security.txt)|Ingen oppgitt|security.txt utløp 2025-12-13. Bruk policysiden.|
|[Vestre Viken](https://www.vestreviken.no)|[security.txt](https://www.vestreviken.no/.well-known/security.txt)|Ingen oppgitt|Omfattet av felles policy for Helse Sør-Øst. Ingen pengedusør.<br>[Sykehuspartner HF](https://www.sykehuspartner.no/4a7d73/siteassets/documents/sikkerhet/sikkerhet---regionale-bruksvilkar/en-38-responsible-disclosure-policy.pdf)|
|[Vipps](https://vipps.no)|[Retningslinjer](https://vipps.no/sikkerhet/responsible-disclosure-policy/)<br>[security.txt](https://vipps.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Visma](https://visma.no)|[Intigriti](https://app.intigriti.com/researcher/programs/visma/VismaResponsibleDisclosure)|👕 Profilartikler<br>🏆 Hall of Fame|[Visma](https://www.visma.com/trust-centre/responsible-disclosure)|
|[Voss herad](https://voss.herad.no)|[Retningslinjer](https://voss.herad.no/security/policy)<br>[security.txt](https://voss.herad.no/.well-known/security.txt)|🏆 Hall of Fame||
|[Vy](https://www.vy.no)|[Retningslinjer](https://www.vy.no/en/conditions-and-privacy/vulnerability-disclosure-policy)<br>[security.txt](https://www.vy.no/.well-known/security.txt)|Ingen oppgitt|Tidligere NSB.|
|[Whereby](https://whereby.com)|[Retningslinjer](https://whereby.com/information/security/vdp/)|🏆 Hall of Fame|Eventuell kompensasjon vurderes individuelt.|
|[Yara](https://www.yara.com)<br>⚠️ Usikker|[Retningslinjer](https://vdp.yara.com/)|🏆 Hall of Fame (ubekreftet)|TLS-sertifikatet stemte ikke med domenet ved kontroll.|

## Kun kontaktinformasjon

Virksomheter med en publisert sikkerhetskontakt, men uten egne retningslinjer vi kjenner til.

|Virksomhet|Rapportering|Dusør|Merknad og kilde|
|---|---|---|---|
|[Bane NOR](https://www.banenor.no)<br>⚠️ Usikker|[security.txt](https://www.banenor.no/.well-known/security.txt)|Ingen oppgitt|Automatisk kontroll ble blokkert i desember 2026.|
|[BankID Norge](https://www.bankid.no)|[security.txt](https://bankid.no/.well-known/security.txt)|🏆 Hall of Fame|Ingen egen policyside funnet, bare security.txt.|
|[DNB](https://www.dnb.no)|[security.txt](https://www.dnb.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: irt@dnb.no.|
|[Forsvaret](https://www.forsvaret.no)|[security.txt](https://www.forsvaret.no/.well-known/security.txt)|Ingen oppgitt||
|[Gelato](https://www.gelato.com)|[security.txt](https://www.gelato.com/.well-known/security.txt)|Ingen oppgitt|Rapporter sårbarheter til responsible.disclosure@gelato.com.<br>[Gelato Trust Centre](https://www.gelato.com/trust)|
|[Gjensidige](https://www.gjensidige.no)|[security.txt](https://www.gjensidige.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: sikkerhet@gjensidige.no.|
|[Handelsbanken](https://www.handelsbanken.no)|[security.txt](https://www.handelsbanken.se/.well-known/security.txt)|Ingen oppgitt|Konsernets SIRT dekker handelsbanken.no.<br>[Trusted Introducer](https://tf-csirt.org/trusted-introducer/directory/teams/handelsbanken-sirt/)|
|[Helse Bergen](https://www.helse-bergen.no)|[security.txt](https://www.helse-bergen.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: security@nhn.no. Filen er felles for flere sykehusnettsteder.|
|[Helse Møre og Romsdal](https://www.helse-mr.no)|[security.txt](https://www.helse-mr.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: security@nhn.no. Filen er felles for flere sykehusnettsteder.|
|[Helse Stavanger](https://www.helse-stavanger.no)|[security.txt](https://www.helse-stavanger.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: security@nhn.no. Filen er felles for flere sykehusnettsteder.|
|[Holtålen kommune](https://holtalen.kommune.no)<br>⚠️ Usikker|[security.txt](https://holtalen.kommune.no/.well-known/security.txt)|Ingen oppgitt|Kontaktfilen ga HTTP 404 ved kontroll i desember 2026.|
|[Kongsberg Gruppen](https://www.kongsberg.com)|[security.txt](https://www.kongsberg.com/.well-known/security.txt)|Ingen oppgitt|Kontakt oppgitt som fritekst.|
|[NAV](https://www.nav.no)|[security.txt](https://nav.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: soc@nav.no.|
|[Nordlandssykehuset](https://www.nordlandssykehuset.no)|[security.txt](https://www.nordlandssykehuset.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: security@nhn.no. Filen er felles for flere sykehusnettsteder.|
|[Norkart](https://www.norkart.no)|[security.txt](https://norkart.no/.well-known/security.txt)|🏆 Hall of Fame||
|[NTNU](https://www.ntnu.no)|[security.txt](https://www.ntnu.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: soc@ntnu.no.|
|[Ringerike kommune](https://www.ringerike.kommune.no)<br>⚠️ Usikker|[security.txt](https://www.ringerike.kommune.no/.well-known/security.txt)|Ingen oppgitt|security.txt utløp 2026-10-13. Bekreft kontaktinformasjonen med kommunen.|
|[Sbanken](https://www.sbanken.no)|[security.txt](https://sbanken.no/.well-known/security.txt)|Ingen oppgitt|Del av DNB, kontakt irt@dnb.no.|
|[Skatteetaten](https://www.skatteetaten.no)|[security.txt](https://www.skatteetaten.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: csirt@skatteetaten.no.|
|[St. Olavs hospital](https://www.stolav.no)|[security.txt](https://www.stolav.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: security@nhn.no. Filen er felles for flere sykehusnettsteder.|
|[Stange kommune](https://www.stange.kommune.no)|[security.txt](https://www.stange.kommune.no/.well-known/security.txt)|Ingen oppgitt||
|[Statens vegvesen](https://www.vegvesen.no)|[security.txt](https://www.vegvesen.no/.well-known/security.txt)|Ingen oppgitt||
|[Statkraft](https://www.statkraft.com)|[Kontakt](https://www.statkraft.com/about-statkraft/irt/)<br>[security.txt](https://www.statkraft.com/.well-known/security.txt)|Ingen oppgitt|IRT-kontakt: csirt@statkraft.com, ingen egen policyside.|
|[Søndre Land kommune](https://www.sondre-land.kommune.no)<br>⚠️ Usikker|[security.txt](https://www.sondre-land.kommune.no/.well-known/security.txt)|Ingen oppgitt|security.txt utløp 2024-01-31. Bekreft kontaktinformasjonen med kommunen.|
|[Telenor](https://www.telenor.no) - Telenor Norge|[security.txt](https://www.telenor.no/.well-known/security.txt)|Ingen oppgitt||
|[Trøndelag fylkeskommune](https://www.trondelagfylke.no)<br>⚠️ Usikker|[security.txt](https://trondelagfylke.no/.well-known/security.txt)|Ingen oppgitt|Kontaktfilen ga HTTP 404 ved kontroll i desember 2026.|
|[Universitetssykehuset Nord-Norge](https://www.unn.no)|[security.txt](https://www.unn.no/.well-known/security.txt)|Ingen oppgitt|Kontakt: security@nhn.no. Filen er felles for flere sykehusnettsteder.|
|[Valgdirektoratet](https://www.valg.no)|[security.txt](https://www.valg.no/.well-known/security.txt)|🏆 Hall of Fame|Kontakt: sikkerhet@valg.no.|
<!-- programs:end -->

## Hall of Fame

Disse virksomhetene kan gi offentlig anerkjennelse til dem som melder fra om sårbarheter. Vilkårene varierer.

<!-- halloffame:start -->
- [BankID Norge](https://bankid.no/.well-known/security.txt)
- [Bærum kommune](https://www.baerum.kommune.no/.well-known/security.txt)
- [Digdir](https://www.digdir.no/digdir/responsible-disclosure-policy/6386)
- [Gi Effektivt](https://gieffektivt.no/responsible-disclosure)
- [Horde](https://horde.no/responsible-disclosure/)
- [ITX Norge](https://itxuc.com/vulnerability-disclosure-policy/)
- [Kartverket](https://vdp.kartverket.no/responsible-disclosure-policy.txt)
- [NBIM](https://www.nbim.no/en/responsible-disclosure-policy/)
- [NBX](https://openbugbounty.org/bugbounty/nbxsec/)
- [Nordnet](https://www.nordnet.se/security-disclosure)
- [Norkart](https://norkart.no/.well-known/security.txt)
- [Norsk Helsenett / Helsenorge](https://www.nhn.no/.well-known/vulnerability-disclosure.html)
- [NRK](https://info.nrk.no/responsible-disclosure-policy/)
- [Oslo kommune](https://www.oslo.kommune.no/security-policy/)
- [PostNord](https://vdp.postnord.com/)
- [reMarkable](https://support.remarkable.com/s/article/Vulnerability-Disclosure-Policy)
- [Signicat](https://app.intigriti.com/programs/signicat/signicatresponsibledisclosure/detail)
- [TV 2](https://info.tv2.no/info/artikkel/responsible-disclosure-policy)
- [Universitetet i Oslo](https://www.uio.no/english/services/it/security/cert/vulnerability-disclosure-policy.html)
- [Valgdirektoratet](https://www.valg.no/.well-known/security.txt)
- [Vend](https://vend.com/responsible-disclosure-policy.txt)
- [Vipps](https://vipps.no/sikkerhet/responsible-disclosure-policy/)
- [Visma](https://app.intigriti.com/researcher/programs/visma/VismaResponsibleDisclosure)
- [Voss herad](https://voss.herad.no/security/policy)
- [Whereby](https://whereby.com/information/security/vdp/)
<!-- halloffame:end -->

## Bidra

Mangler en oppføring, eller har du funnet en feil? [Opprett en sak](../../issues/new/choose) med lenke til en offentlig kilde, eller [foreslå en endring](CONTRIBUTING.md).

## Ressurser

- [disclose.io](https://disclose.io/) har veiledning om ansvarlig rapportering.
- [Nasjonal sikkerhetsmyndighet](https://nsm.no/) gir råd om digital sikkerhet.
- [Dusørjegerne](https://www.kode24.no/tag/dus%C3%B8rjegerne) er en intervjuserie fra kode24.
- [securitytxt.no](https://web.archive.org/web/20260517123123/https://securitytxt.no/) er en arkivert oversikt over `security.txt` i offentlig sektor.

## English guide

This directory lists Norwegian organizations that accept vulnerability reports, with links to their own policies and contacts. Find a [public bug bounty program](#offentlige-programmer), an [invite-only program](#private-programmer), a [vulnerability disclosure policy](#ansvarlig-rapportering) or a [security contact](#kun-kontaktinformasjon).

Read the organization's current terms first. Neither this directory nor a `security.txt` file grants permission to test.

| Norwegian | English |
|---|---|
| Virksomhet | Organization |
| Rapportering | Where to report |
| Retningslinjer | Policy |
| Dusør | Reward |
| Penger | Money |
| Profilartikler | Merchandise |
| Ukjent, Ingen oppgitt | Unknown, None stated |
| Merknad og kilde | Notes and source |
| Usikker, På pause, Stengt | Uncertain, Paused, Closed |

The [data file](programs.yaml) has English notes for each entry. See also the [source review](QA.md) and [how to contribute](CONTRIBUTING.md).

---

Oversikten bygger på [Roy Solbergs norske bug bounty-program](https://github.com/roys/norske-bug-bounty-program). Denne utgaven inneholder flere rapporteringskanaler, oversettelser og rettelser.

Ved gjenbruk, oppgi ahmadscience og bidragsytere og lenk til dette repositoriet.

[Datagrunnlag](programs.yaml) · [Kvalitetskontroll](QA.md) · [CC BY 4.0](LICENSE) © ahmadscience og bidragsytere
