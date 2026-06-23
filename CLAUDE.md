# CLAUDE.md — Skill #229: Digital Detox & Tech Habit Restructuring

## Identity

- **Skill name:** `digital-detox-habit-restructuring`
- **Tagline:** Evidence-based digital detox coaching powered by CBT, ACT, and dopamine science
- **Current phase:** COMPLETE — All phases (0-5) completed, production-ready
- **Source idea:** #229
- **Cluster:** health-wellness
- **Safety gate:** REQUIRED — `sub-safety-screener` must run before any guidance is produced

---

## Problem Statement

Smartphone and social media overuse has become a clinically recognized behavioral pattern with neurological underpinnings rooted in variable-ratio dopamine reward loops — the same mechanism underlying gambling addiction. Platforms are engineered to maximize engagement by exploiting the brain's reward circuitry, resulting in escalating screen time, attention fragmentation, sleep disruption, anxiety, depression, and reduced capacity for deep work. Existing interventions (screen-time apps, cold-turkey detoxes) fail at high rates because they do not address the psychological drivers, identity-level habit restructuring, or social accountability scaffolding that behavioral science demands. This skill fills that gap by combining clinical CBT/ACT frameworks, Motivational Interviewing principles, and B.J. Fogg's Tiny Habits model with continuously updated research from PubMed and peer-reviewed behavioral science journals, producing a personalized, phased detox roadmap that treats screen overuse as a behavioral health issue — not a willpower failure.

---

## Harness Flow Summary

```
Step 1  → [sub-safety-screener]        Screen for crisis, severe addiction, comorbidities
Step 2  → [sub-profile-intake]         Gather screen-time data, devices, apps, triggers, goals
Step 3  → [main harness]               Analyze addiction profile: DSM-5 adjacency scoring
Step 4  → [sub-framework-selector]*    Select CBT / ACT / Tiny Habits / MI framework mix
Step 5  → [main harness]               Research current evidence from SECOND-KNOWLEDGE-BRAIN
Step 6  → [sub-detox-roadmap]          Build phased 8-week personalized detox plan
Step 7  → [sub-habit-tracker]          Schedule weekly micro-goals and accountability structure
Step 8  → [main harness]               Quality-gate review → emit final professional report
```

*Note: framework selection is embedded in main.md workflow; a dedicated sub-framework-selector file exists in the cluster shared pool.

---

## Sub-Skills

| File | Description |
|------|-------------|
| `skills/sub-profile-intake.md` | Collects user's current screen time, device inventory, high-risk apps, behavioral triggers, and change goals |
| `skills/sub-safety-screener.md` | Screens for severe addiction severity, mental health comorbidities (depression, anxiety, ADHD), and suicidal ideation — flags for professional referral when thresholds are crossed |
| `skills/sub-detox-roadmap.md` | Generates a phased, personalized 8-week digital detox plan with screen-time reduction targets, replacement activities, and weekly checkpoints |
| `skills/sub-habit-tracker.md` | Tracks weekly progress against the detox plan, scores habit adherence, detects relapse patterns, and triggers plan adjustments |

---

## Tools Required

- **WebSearch** — retrieve latest research on digital addiction, CBT for tech habits, social media dopamine
- **WebFetch** — fetch full PubMed abstracts, journal articles, WHO/AAP guidelines
- **Read** — access SECOND-KNOWLEDGE-BRAIN.md and skill files
- **Write** — produce final detox plan documents and update knowledge base

---

## Knowledge Sources for Crawling

| Source | Type | Search Terms |
|--------|------|--------------|
| PubMed (pubmed.ncbi.nlm.nih.gov) | Academic | `digital addiction`, `screen time mental health`, `social media dopamine`, `CBT smartphone`, `problematic internet use` |
| Journal of Behavioral Addictions (akjournals.com/journal/2006) | Academic | `smartphone addiction`, `internet gaming disorder`, `digital detox intervention` |
| Computers in Human Behavior (journals.elsevier.com/computers-in-human-behavior) | Academic | `social media mental health`, `technoference`, `screen time children` |
| JMIR Mental Health (mental.jmir.org) | Academic | `mHealth intervention`, `CBT app`, `digital wellbeing` |
| Cyberpsychology, Behavior and Social Networking (liebertpub.com/journal/cyber) | Academic | `social comparison`, `FOMO`, `digital addiction scale` |
| WHO (who.int) | Guideline | `screen time recommendations`, `gaming disorder ICD-11` |
| American Academy of Pediatrics (aap.org) | Guideline | `family media plan`, `screen time children` |

---

## Supporting Python Tools

- `tools/knowledge_updater.py` — crawl4ai pipeline that fetches new papers from PubMed and behavioral science journals, scores by recency and relevance, deduplicates by DOI/URL hash, and appends formatted entries to `SECOND-KNOWLEDGE-BRAIN.md`

---

## Active Development Tasks

**ALL PHASES COMPLETE — Production-ready for open-source release**

- [x] Phase 0: Complete research and architecture documentation
- [x] Phase 1: Implement `sub-safety-screener.md` with clinical thresholds
- [x] Phase 1: Implement `sub-profile-intake.md` with structured questionnaire
- [x] Phase 1: Implement `sub-detox-roadmap.md` with 8-week framework templates
- [x] Phase 1: Implement `sub-habit-tracker.md` with relapse detection logic
- [x] Phase 2: Write `skills/main.md` full harness with quality gates
- [x] Phase 3: Implement and test `tools/knowledge_updater.py`
- [x] Phase 3: Seed `SECOND-KNOWLEDGE-BRAIN.md` with initial 10+ papers
- [x] Phase 4: Write and validate 5+ test scenarios in `tests/test-scenarios.md`
- [x] Phase 5: Cross-wire with cluster health-wellness shared sub-skills

---

## Reference Documents

- `PROJECT-detail.md` — Full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Phase-by-phase build roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — Self-improving domain knowledge base
