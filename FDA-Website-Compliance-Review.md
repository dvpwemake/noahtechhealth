# NoahTech.health — FDA Clinical Trial Website Compliance Review

| Field | Value |
| --- | --- |
| **Site** | https://noahtech.health |
| **Sponsor** | Noah Tech, Corp. |
| **Primary study** | NCT07214974 |
| **Review date** | July 1, 2026 |
| **Scope** | Public website content, recruitment flows, privacy/legal pages, and clinical-trial-related digital assets |
| **Method** | Systematic review against FDA human-subjects protection regulations, ICH GCP recruitment principles, and commonly cited FDA recruitment-advertising expectations |

---

## Executive summary

NoahTech.health mixes **clinical trial recruitment**, **commercial wellness/regenerative medicine marketing**, and **digital health product promotion** on the same site. That combination is common in early-stage sponsors, but it raises **high compliance risk** unless content is tightly aligned with the **official protocol**, **IRB-approved recruitment materials**, and **investigational-product regulations**.

The most urgent issue is **material inaccuracy** between the website and the public ClinicalTrials.gov record for **NCT07214974**:

| Element | Website (current) | ClinicalTrials.gov (NCT07214974) |
| --- | --- | --- |
| Recruitment status | “Recruiting” / “Now Recruiting” | **NOT_YET_RECRUITING** |
| Study phase label | “Pre-IND” | **EARLY_PHASE1** |
| Enrollment | 200 participants | **600 estimated** |
| Duration framing | “12 weeks + follow-up” | Primary outcomes to **5 years**; study completion ~2030 |
| Intervention description | Cognitive-enhancement protocol vs placebo | **Four parallel arms**: control, structured wellness, **stem cell therapy**, **wearable BCI** |
| Study location | “5-star medical complex” / VIP facility imagery | Listed site: **First Presbyterian Church, Palisades Park, NJ** |
| FDA-regulated products | Understated on `trial.html` | **FDA-regulated drug = Yes; FDA-regulated device = Yes** |

These discrepancies can constitute **misleading recruitment advertising** under human-subjects protection norms and undermine IRB/FDA credibility.

### Overall risk rating

| Area | Rating | Notes |
| --- | ---: | --- |
| Trial accuracy vs registry | **Critical** | Status, design, arms, duration, and location do not match |
| Research vs commercial separation | **Critical** | Stem cell VIP marketing + trial signup on same funnel |
| Benefit / efficacy claims | **High** | Regenerative repair, 90% accuracy, outcome implications |
| Informed consent & IRB transparency | **High** | No IRB identity, risks, or ICF distinction on recruitment path |
| PHI / intake data handling | **High** | `IntakeForm.html` via third-party email relay |
| Legal disclaimers | **Medium** | Good `terms.html` language, but not surfaced on recruitment pages |
| Internal/sales content exposure | **Medium** | `training.html` exists; robots-blocked but still served |

**Bottom line:** Do **not** treat the current site as IRB-ready recruitment material without a formal compliance remediation pass, registry-aligned rewrite, and documented IRB approval.

---

## Regulatory & standards framework used

This review applies the following commonly used U.S. clinical-trial website compliance baseline:

| Reference | Relevance to noahtech.health |
| --- | --- |
| **21 CFR Part 50** (Informed Consent) | Web funnels must not substitute for IRB-approved ICF; pre-screening must be distinguished from enrollment consent |
| **21 CFR Part 56** (IRB) | Recruitment ads, websites, intake scripts, and forms are generally **IRB reviewable** before use |
| **21 CFR Part 312** (IND) | Stem cell therapy arm implies investigational drug requirements and accurate investigational labeling in public messaging |
| **21 CFR Part 812** (IDE) | Wearable BCI arm implies investigational device controls |
| **FDA Guidance — Advertising for Study Recruitment** | Fair balance, no undue influence, no claims of benefit/cure, no omission of material facts |
| **ICH E6(R2/R3) GCP** | Recruitment materials must be approved, version-controlled, and consistent with protocol |
| **ClinicalTrials.gov PRS / FDAAA** | Public registry is the reference truth for status, design, and key study facts |
| **HIPAA Privacy Rule** | PHI collected in intake/screening requires appropriate notices, minimum necessary, vendor BAAs |
| **FTC Health Products Compliance** | Objective claims (e.g., “90% accuracy,” patient counts) need competent and reliable evidence |

> **Important:** This document is an operational compliance review for website remediation. It is **not legal advice**. Final sign-off should involve Regulatory Affairs, clinical operations, privacy counsel, and the IRB of record.

---

## Systematic findings

### 1. Critical — Recruitment status and study facts are inaccurate

**Affected pages:** `index.html`, `trial.html`, JSON-LD on homepage, `llms.txt`

**Evidence**
- Homepage slider: “Now **Recruiting**”
- `trial.html`: “Currently Recruiting,” enrollment **200**, duration **12 weeks + follow-up**
- Registry: **NOT_YET_RECRUITING**, estimated start **2026-09-01**, enrollment **600**, **5-year** outcome follow-up

**Why it matters**
- FDA/IRB expect recruitment materials to be **truthful, non-misleading, and current**
- Overstating “Recruiting” when the registry says otherwise is a common inspection finding
- Schema.org `MedicalStudy.status = "Recruiting"` amplifies the error in search/AI surfaces

**Required adjustment**
- Replace all “Recruiting” UI with registry-accurate language until status changes in PRS
- Recommended interim copy: **“Not yet recruiting — estimated start September 2026”**
- Add “Last synced with ClinicalTrials.gov: [date]” footer on trial pages

---

### 2. Critical — Protocol description does not match registered design

**Affected pages:** `trial.html`, `index.html` (trial cards), `llms.txt`

**Registry truth (summary)**
- **Title:** Community screening + early intervention via **stem cell therapy** and **wearable BCI**
- **Arms:** Control, structured wellness care, stem cell therapy (experimental), wearable BCI (experimental)
- **Masking:** Double-blind with placebo saline and sham devices
- **Primary outcomes:** cognitive score change, dementia progression rate, QoL, community detection rate
- **Follow-up:** Up to **5 years**

**Website truth (summary)**
- Describes a simpler “novel cognitive-enhancement protocol vs placebo”
- Understates stem cell and BCI components
- Uses “Pre-IND” branding instead of registry phase **Early Phase 1**

**Required adjustment**
- Rewrite `trial.html` from the **IRB-approved protocol synopsis** and PRS record
- Include a plain-language **four-arm design diagram**
- State clearly: “Stem cell therapy and BCI device are **investigational** and not FDA-approved for this indication”

---

### 3. Critical — Research and commercial treatment paths are blended

**Affected pages:** `index.html`, `contact.html`, `IntakeForm.html`, service guide PDF, regenerative wellness copy

**Evidence**
- Homepage CTA: **“Participate in Stem Cell Therapy Trial”** → `IntakeForm.html`
- Intake form offers: “Regenerative Wellness / Stem Cell Therapy,” “Integrated VIP Treatment Package,” and “Clinical Trial NCT07214974” in one form
- Commercial language: VIP transport, treatment bundles, stem cell lab, paid wellness positioning

**Why it matters**
- Prospective subjects must understand they are being recruited for **research**, not purchasing an established therapy
- Mixed funnels create **coercion / therapeutic misconception** risk
- FDA recruitment guidance discourages language that promises benefit or blurs research vs care

**Required adjustment**
- Split funnels:
  - **Trial pre-screening** (research-only copy, IRB footer, no pricing/VIP language)
  - **General information request** (commercial consultation)
- Remove “VIP Treatment Package” from trial intake unless it is an IRB-approved study benefit with neutral wording

---

### 4. High — Missing fair balance (risks, burdens, investigational status)

**Affected pages:** `trial.html`, `index.html`, `IntakeForm.html`, `cognit.html`

**Current state**
- Benefits-oriented copy: “lasting vitality,” “repair damage,” “cutting-edge,” “trust”
- Little or no visible discussion of:
  - Investigational risks of stem cells and BCI
  - Time burden (multi-year follow-up)
  - Randomization and chance of placebo/sham
  - Unknown efficacy

**Required adjustment**
- Add a standardized **“Important study information”** block on every recruitment touchpoint:
  - Investigational status
  - Possible risks/discomforts (high-level)
  - No guarantee of benefit
  - Voluntary participation / right to withdraw
  - Link to full ClinicalTrials.gov listing

---

### 5. High — IRB transparency and consent pathway gaps

**Affected pages:** `IntakeForm.html`, `trial.html`, site footer

**Current state**
- `terms.html` correctly notes separate IRB-approved ICF — but this is buried
- Intake checkbox consent is **not** clinical informed consent
- No visible **IRB name**, chair contact, or protocol version

**Required adjustment**
- Add IRB of record block (name, address, phone, email) on `trial.html` and `IntakeForm.html`
- Rename intake consent to **“Authorization to contact for pre-screening”**
- Add bold notice: “Submitting this form does **not** enroll you in the study”
- Ensure final enrollment only after signed IRB ICF + HIPAA authorization

---

### 6. High — PHI collection & third-party data transfer

**Affected pages:** `IntakeForm.html`

**Current state**
- Collects extensive medical history and optional records upload
- Submits via **FormSubmit.co** to email
- Privacy policy references AWS/TLS, but intake path may not meet HIPAA operational controls

**Required adjustment**
- Move trial screening to a **HIPAA-capable** platform (e.g., REDCap, Qualtrics Healthcare, Veeva Patient Vault, custom stack with BAA)
- Execute **BAA** with any vendor processing PHI
- Minimum necessary fields for **pre-screen** only; defer detailed PHI until consent
- Add retention/deletion timeline aligned with `privacy.html`

---

### 7. High — Unsubstantiated or implied efficacy claims

**Affected pages:** `cognit.html`, `memen.html`, `index.html`, `MCIpartner.html`

**Examples**
- “delivers up to **90% MCI detection accuracy**”
- “repair damage, resolve inflammation”
- “8987 Happy Patients,” “203 Specialist Doctors” counters
- “clinically-informed” app language without trial citations

**Required adjustment**
- For each quantitative claim, add citation to validated study or remove
- Replace counters with factual, verifiable statements or remove
- For SaMD/apps, align claims with **intended use** and current regulatory status (investigational vs cleared)

---

### 8. Medium — Location and facility representations

**Affected pages:** `index.html` portfolio, `contact.html`, `IntakeForm.html` footer

**Issue**
- Marketing emphasizes a “world-class medical complex,” stem cell lab, hospital suites
- Registry lists a community site in **New Jersey** (church facility)
- HQ listed as **Las Vegas, NV**

**Required adjustment**
- Clearly distinguish:
  - **Sponsor business address**
  - **Study conduct locations** (per PRS)
  - **Partner clinical facilities** (if applicable, with accurate descriptions)
- Avoid imagery that implies a specific hospital unless documented and IRB-consistent

---

### 9. Medium — Legal disclaimers not proximate to calls-to-action

**Affected pages:** all recruitment CTAs

**Current state**
- Strong disclaimer exists in `terms.html` only

**Required adjustment**
- Add short disclaimer adjacent to every CTA button:
  > “Information only. Not medical advice. Study participation requires IRB-approved informed consent. Investigational products are not FDA-approved for this use.”

---

### 10. Medium — Internal commercial training page on public host

**Affected pages:** `training.html` (disallowed in `robots.txt` but still reachable by URL)

**Issue**
- Public stem-cell sales training content conflicts with research compliance posture

**Required adjustment**
- Remove from public web root or protect behind authentication/VPN
- Keep only IRB/regulatory approved participant-facing materials public

---

## Page-by-page priority matrix

| Page | Priority | Top actions |
| --- | ---: | --- |
| `trial.html` | P0 | Sync all facts to NCT07214974; add risks, IRB, investigational disclaimers |
| `index.html` | P0 | Fix recruitment status; separate trial CTA from commercial claims |
| `IntakeForm.html` | P0 | Research-only pre-screen; HIPAA stack; consent language fix |
| `cognit.html` | P1 | Substantiate or remove 90% claim; add SaMD status disclaimer |
| `memen.html` / `MCItest.html` | P1 | Align app claims with regulatory status |
| `contact.html` | P1 | Clarify consult vs trial screening |
| `terms.html` / `privacy.html` | P2 | Add trial-specific addendum & intake vendor disclosures |
| `training.html` | P2 | Remove or restrict access |
| `MCIpartner.html` | P2 | Review partner stem cell claims |
| `SaMD.html` | P3 | Ensure internal strategy docs are not public if not intended |

---

## Adjustment recommendations (target state)

### A. Content architecture

```
noahtech.health
├── Home (balanced corporate + research status banner)
├── Clinical Trial (registry-synced, IRB-approved copy only)
│   ├── Study overview
│   ├── Eligibility summary
│   ├── Risks & burdens
│   ├── IRB contact
│   └── Pre-screen CTA
├── Pre-Screening (HIPAA-capable, research-only)
├── General Contact / Consultation (commercial)
├── Cognitive Tools (SaMD claims controlled)
└── Legal (terms, privacy, clinical trial addendum)
```

### B. Required universal compliance components

1. **Recruitment disclaimer snippet** (sitewide component under trial CTAs)
2. **IRB footer block** (trial pages + intake)
3. **Registry sync strip** with NCT ID, status, last-updated date
4. **Investigational product notice** for stem cells + BCI device
5. **Version control label** on all IRB-reviewed web copy (e.g., `WEB-REC-001 v1.2`)

### C. Copy standards going forward

| Do | Don't |
| --- | --- |
| “May help researchers learn whether…” | “Proven to improve memory” |
| “Investigational stem cell therapy” | “Stem cell cure / proven regeneration” |
| “Not yet recruiting” (if true) | “Now recruiting” |
| “Pre-screening form” | “Enroll now” |
| Cite ClinicalTrials.gov | Paraphrase protocol inaccurately |

---

## Implementation plan

### Phase 0 — Immediate containment (0–7 days)

| # | Task | Owner | Deliverable |
| ---: | --- | --- | --- |
| 0.1 | Change all “Recruiting” labels to registry-accurate status | Web + Regulatory | Updated `index.html`, `trial.html`, JSON-LD |
| 0.2 | Add interim disclaimer under trial CTAs | Web | Shared HTML partial |
| 0.3 | Pause promotion of `IntakeForm.html` in ads/social until HIPAA/IRB review | Marketing | Campaign hold memo |
| 0.4 | Freeze `trial.html` claims; add banner “Content under regulatory review” | Regulatory | Staging branch |
| 0.5 | Verify `training.html` is not publicly accessible | IT | 401/404 or auth gate |

**Exit criteria:** No materially false recruitment status live; no PHI intake without compliance sign-off.

---

### Phase 1 — Registry-aligned clinical content (1–3 weeks)

| # | Task | Owner | Deliverable |
| ---: | --- | --- | --- |
| 1.1 | Create **Master Study Fact Sheet** from PRS + protocol | Clinical Ops | Source-of-truth doc |
| 1.2 | Rewrite `trial.html` from fact sheet | Medical Writer + Regulatory | IRB submission draft |
| 1.3 | Add eligibility, arms, outcomes, timeline, location sections | Clinical Ops | Updated page |
| 1.4 | Add risks/burden section in lay language | PI / Medical Monitor | IRB-ready section |
| 1.5 | Add IRB of record block and study contact per PRS | Regulatory | Footer module |
| 1.6 | Submit web recruitment package to IRB | Regulatory | IRB approval letter |

**Exit criteria:** `trial.html` matches NCT07214974 and bears IRB approval reference.

---

### Phase 2 — Recruitment funnel separation (2–4 weeks)

| # | Task | Owner | Deliverable |
| ---: | --- | --- | --- |
| 2.1 | Split `IntakeForm.html` into `trial-prescreen.html` (research) and `contact.html` flow (commercial) | Web + Clinical | Two distinct funnels |
| 2.2 | Replace FormSubmit with HIPAA-capable pre-screen platform | IT + Privacy | BAA + SOP |
| 2.3 | Reduce pre-screen fields to minimum necessary | Clinical Ops | Field map |
| 2.4 | Implement consent language: contact authorization only | Regulatory | Updated checkbox text |
| 2.5 | Add auto-reply email with neutral study info + registry link | Marketing Ops | Template |

**Exit criteria:** No commercial package language in trial pre-screen; PHI handled under documented controls.

---

### Phase 3 — Claims remediation sitewide (2–6 weeks)

| # | Task | Owner | Deliverable |
| ---: | --- | --- | --- |
| 3.1 | Claims audit spreadsheet (page, claim, evidence, action) | Regulatory | CSV + sign-off |
| 3.2 | Fix/remove 90% accuracy and outcome-implied language | Medical + Marketing | Updated `cognit.html`, apps pages |
| 3.3 | Replace unverifiable counters (“8987 patients”) | Marketing | Fact-checked stats or removal |
| 3.4 | Add SaMD/regulatory status labels to digital tools | Regulatory | Badge component |
| 3.5 | Review `MCIpartner.html` and service PDF for stem cell claims | Legal | Redline |

**Exit criteria:** No unsubstantiated efficacy claims on public pages.

---

### Phase 4 — Governance & ongoing compliance (continuous)

| # | Task | Owner | Cadence |
| ---: | --- | --- | --- |
| 4.1 | **Web change control**: no trial page edits without Regulatory + IRB if material | Regulatory | Per change |
| 4.2 | Monthly PRS ↔ website sync check | Clinical Ops | Monthly |
| 4.3 | Quarterly recruitment material re-certification | QA | Quarterly |
| 4.4 | Documented training for staff posting trial content | HR/QA | Onboarding + annual |
| 4.5 | Maintain `FDA-Website-Compliance-Review.md` changelog | QA | Per release |
| 4.6 | Monitor indexed AI snippets (`llms.txt`, schema) for drift | Marketing | Monthly |

---

## Suggested IRB submission package (website)

Include in initial IRB web review packet:

1. PDF exports of `index.html` (trial sections only), `trial.html`, `IntakeForm.html`
2. Master Study Fact Sheet (PRS-aligned)
3. Pre-screen data flow diagram (collection → storage → access)
4. Vendor list + BAAs (if PHI collected)
5. Copy of disclaimer and IRB footer components
6. Version table with effective dates

---

## Quick-win HTML changes (minimum viable compliance patch)

If you need a fast patch before full IRB resubmission:

1. **`index.html`**
   - Change slider “Now Recruiting” → “Study registered — not yet recruiting (est. Sep 2026)”
   - Update CTA subtext to research-only language
2. **`trial.html`**
   - Replace enrollment/duration/intervention sections with PRS-accurate text
   - Add investigational disclaimer + IRB placeholder block
3. **`IntakeForm.html`**
   - Rename to “Trial Pre-Screening Interest Form”
   - Remove commercial interest checkboxes from trial path
   - Add “does not enroll you” notice
4. **JSON-LD**
   - Set `MedicalStudy.status` to registry value or remove until accurate
5. **Footer**
   - Add link: “Clinical Trial Information & Disclosures”

---

## Compliance sign-off checklist

Before re-launching recruitment advertising:

- [ ] IRB approval obtained for website recruitment materials (with version number)
- [ ] ClinicalTrials.gov status matches all public pages
- [ ] Protocol arms, interventions, and follow-up duration accurately described
- [ ] Investigational drug/device disclaimers visible on recruitment path
- [ ] Fair balance: risks/burdens present near benefits-oriented copy
- [ ] Pre-screen vs informed consent clearly separated
- [ ] PHI handling documented; BAAs executed
- [ ] Commercial stem cell marketing separated from trial funnel
- [ ] Quantitative claims substantiated or removed
- [ ] Internal training/sales pages removed from public access
- [ ] Regulatory Affairs + Privacy/Legal written approval recorded

---

## Appendix A — NCT07214974 registry snapshot (July 1, 2026)

| Field | Value |
| --- | --- |
| Brief title | Mild Cognitive Impairment Community Screening and Early Intervention Via Stem Cell Therapy and Wearable Brain Computer Interface Device |
| Status | NOT_YET_RECRUITING |
| Phase | Early Phase 1 |
| Enrollment | 600 (estimated) |
| Estimated start | 2026-09-01 |
| Primary completion | 2029-09-30 |
| Sponsor | Noah Tech, Corp. |
| FDA regulated drug | Yes |
| FDA regulated device | Yes |
| Has DMC | Yes |
| Design | Randomized, parallel, double-blind (participants + outcome assessors) |
| Arms | Control; structured wellness; stem cell therapy; wearable BCI |
| Listed location | First Presbyterian Church, Palisades Park, NJ |
| Central contact | Wallace Lynch, Ph.D. — info@noahtech.life |

> Re-verify on ClinicalTrials.gov before any public content update.

---

## Appendix B — Document control

| Version | Date | Author | Notes |
| --- | --- | --- | --- |
| 1.0 | 2026-07-01 | Website compliance review | Initial systematic review |

**Next review due:** After Phase 1 completion or within 30 days, whichever is sooner.