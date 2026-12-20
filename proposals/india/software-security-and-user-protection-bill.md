# Software Security and User Protection Bill

Status: Citizen draft — not enacted law

Version: 0.1 | Prepared for public consultation, December 2026 | AI-assisted draft; not yet reviewed by legislative counsel.

## Jurisdiction

Union of India. Proposed standalone legislation or suitable amendments to the Information Technology Act, 2000, with corresponding consumer protection and enforcement provisions. Draft section numbers below are provisional.

## Problem

Undisclosed software vulnerabilities can be discovered independently by criminals, commercial spyware suppliers, governments and others. Even where a vulnerability is retained for a legitimate purpose, undisclosed weaknesses can expose innocent users. A software vendor may also have weak incentives to pursue misuse or compensate victims. This proposal makes disclosure, lawful enforcement and user protection enforceable duties.

## Evidence

CERT-In publishes a responsible vulnerability disclosure policy; its May 2022 FAQ (Q15) clarified that reporting a vulnerability in isolation from a cybersecurity incident was not mandatory at that time. The EU Cyber Resilience Act, Article 14, establishes reporting obligations for manufacturers aware of actively exploited vulnerabilities. These precedents are not identical to the broader third-party disclosure or worldwide contractual obligations proposed here.

## Proposed legislative text

### 1. Scope and definitions

(a) A covered provider is a person or entity that commercially supplies, licenses, operates, distributes or makes software or digital services available to users in India, whether for payment or free of charge.

(b) A critical vulnerability is a verified flaw that creates a serious and reasonably foreseeable risk to confidentiality, integrity, availability, or personal safety, evaluated against risk and severity criteria prescribed by the designated authority.

(c) A covered user or discoverer includes any person or organization that acquires knowledge of such a flaw in a covered product. Duties apply within lawful Indian jurisdiction and through agreed global contractual terms; foreign enforcement remains subject to applicable law.

### 2. Confidential mandatory disclosure

A covered developer, researcher, exploit broker or other discoverer who becomes aware of a verified critical vulnerability shall notify the affected provider or designated national cybersecurity authority confidentially within 72 hours, or sooner for imminent harm, subject to prescribed exceptions. Provide enough information to validate and remedy the issue safely. The authority shall coordinate disclosure without public release of actionable details before reasonable mitigation. Deliberate concealment or unauthorized commercial exploitation shall attract proportionate penalties under the law.

### 3. Uniform worldwide terms of use

As a condition of supplying a covered product in India, the provider shall include materially equivalent vulnerability disclosure and anti-exploitation duties in the product's terms of use and licensing agreements worldwide, including free versions, enterprise licensing and distribution through affiliates or intermediaries. A region-specific carve-out intended to defeat the Indian protections is prohibited. The provider shall document genuine conflicts with mandatory foreign law and notify the designated authority for a reasoned determination; no clause may require unlawful conduct or bind non-parties by contract alone.

The terms must provide a confidential reporting mechanism, protect good-faith research, prohibit unauthorized exploitation, and explain enforcement and victim remedies. These contractual obligations supplement, and do not replace, statutory duties.

### 4. Provider duties on notice

Upon credible evidence of a critical vulnerability or unlawful exploitation, a provider shall promptly triage and investigate, preserve relevant evidence lawfully, assess and mitigate the risk, notify CERT-In and affected users as required, and publish a safe remediation notice when appropriate. The provider shall maintain a secure disclosure channel, periodic security reviews and a written record of actions and reasons. Remediation deadlines shall reflect severity, feasibility and public risk; any extension must be justified and reviewable.

### 5. Duty to pursue lawful enforcement and compensation

Upon credible evidence that a user or third party unlawfully exploits, deliberately conceals or commercially transfers a critical vulnerability in violation of law or applicable terms, the provider shall make appropriate referrals to competent authorities, cooperate with investigations, preserve relevant evidence and diligently pursue available civil and contractual remedies where proportionate and supported by evidence.

Providers shall seek the strongest proportionate remedies lawfully available, including injunctions and recovery of damages, and facilitate compensation claims of affected Indian users. Where prosecution is warranted, the provider shall cooperate with public prosecutors and competent courts; it cannot dictate prosecution outcomes, convictions or maximum punishment. The authority may review a provider's reasoned decision not to pursue an unavailable, unsupported or disproportionate action. Settlements shall not extinguish victims' independent rights without lawful consent.

### 6. Accountability for failure to act

A covered provider that knowingly or negligently fails to fulfil the duties in sections 2–5 shall be subject to proportionate regulatory orders and penalties. If an affected Indian user demonstrates harm attributable to that breach, the provider shall be liable for compensation under a statutory cause of action, irrespective of whether a foreign perpetrator can be identified or prosecuted. Where evidence needed to establish breach is exclusively under the provider's control, a court may order preservation and disclosure with appropriate protections and draw lawful inferences from unjustified noncompliance.

Recoverable losses may include proven financial loss, identity restoration costs, privacy harm, reasonable legal costs, business interruption and compensable mental distress, without double recovery. Courts may impose additional remedies for deliberate concealment where authorized by law. The existence of an unknown bug alone does not establish a breach.

### 7. Non-waiver and oversight

Contractual liability exclusions shall not waive statutory protections. Require a designated authority to receive reports, audit compliance, order remediation, investigate noncompliance and publish aggregate transparency statistics. Apply notice, hearing, appeal, confidentiality, evidence preservation and privacy safeguards. Enforcement against foreign entities requires a lawful nexus, applicable process and cooperation where necessary; market restrictions must be proportionate and reviewable.

### 8. Good-faith research and exceptional retention

Protect responsibly conducted security research from retaliation, subject to proportional and lawful testing and confidential reporting. Do not treat accidental discovery, unverified suspicion or good-faith reporting as criminal concealment. Any exceptional national security retention must have a clear legal basis, independent authorization, a specific time limit, documented public-risk assessment and periodic review. Disclosure is the default.

## Impact and safeguards

- **Users:** improved disclosure, victim support and enforceable remedies; avoid excessive collection of personal data during investigations.
- **Software providers:** compliance and litigation costs, especially for small companies; proportional obligations and reasonable implementation periods.
- **Researchers:** safe reporting channels and good-faith protections; avoid incentives to hide findings or stop legitimate research.
- **Authorities:** added oversight and cross-border cooperation requirements; no automatic criminal finding, punishment or forced litigation without evidence.
- **Open-source projects:** distinguish commercial providers from individual non-commercial volunteers; consult on proportionate obligations and upstream reporting.
- **Trade-offs:** potential conflicting foreign laws, uncertain enforceability abroad and over-litigation; require a meaningful Indian nexus, evidence, causation, independent review and judicial discretion. A worldwide contract cannot by itself create criminal jurisdiction.

## Implementation

Request MeitY and CERT-In consultation, legislative counsel review, and public input. Define criticality, reporting timelines, evidentiary standards, exceptions, penalties, jurisdiction and transitional arrangements after stakeholder consultation. Seek independent review of constitutional compatibility, interaction with consumer protection and data protection law, and practical enforceability. Publish the revised proposal and track changes. Submission here does not introduce a Parliamentary Bill.

## Sources

- [CERT-In Responsible Vulnerability Disclosure and Coordination Policy](https://www.cert-in.org.in/RVDCP.jsp)
- [CERT-In May 2022 FAQs, Q15](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf)
- [Information Technology Act, 2000, including section 75 on extraterritorial application](https://www.indiacode.nic.in/bitstream/123456789/13116/1/it_act_2000_updated.pdf)
- [Consumer Protection Act, 2019](https://www.indiacode.nic.in/bitstream/123456789/15256/1/a2019-35.pdf)
- [Bharatiya Nagarik Suraksha Sanhita, 2023, sections 338–339 and 395](https://www.indiacode.nic.in/bitstream/123456789/21920/1/the_bharatiya_nagarik_suraksha_sanhita%2C_2023.pdf)
- [EU Cyber Resilience Act, Regulation (EU) 2024/2847, Article 14](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)

Disclosure: drafted with AI assistance on the initiative of the repository owner. The proposed rules are policy choices, not statements of the law currently in force.
