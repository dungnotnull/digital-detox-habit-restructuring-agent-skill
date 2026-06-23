# PROJECT-detail.md — Skill #229: Digital Detox & Tech Habit Restructuring

## Executive Summary

This skill delivers evidence-based, clinically-grounded digital detox coaching to individuals struggling with smartphone overuse, social media addiction, and compulsive technology engagement. Drawing on Cognitive Behavioral Therapy (CBT), Acceptance & Commitment Therapy (ACT), Motivational Interviewing (MI), and B.J. Fogg's Tiny Habits model, the harness produces a personalized 8-week screen-time reduction roadmap complete with behavioral retraining protocols, weekly micro-goals, relapse detection mechanisms, and accountability scaffolding. The skill continuously ingests new research from PubMed, the Journal of Behavioral Addictions, and related peer-reviewed sources to keep its intervention recommendations current with the evolving evidence base on dopamine dysregulation, neuroplasticity, and behavioral addiction treatment.

---

## Problem Statement

### The Dopamine Hijacking Crisis

Modern digital platforms are engineered with a single optimization objective: maximize time-on-app. To achieve this, product teams systematically exploit variable-ratio reinforcement schedules — the same neurological mechanism that makes slot machines addictive. Every scroll for a new post, every pull-to-refresh, every notification badge activates a dopamine anticipation spike in the nucleus accumbens. Unlike fixed rewards, variable rewards produce the strongest and most persistent behavioral patterns because the brain cannot habituate to an unpredictable stimulus.

The consequences are measurable and severe:

- **Neurological:** Chronic social media use is associated with reduced gray matter density in the anterior cingulate cortex and amygdala hyperreactivity, impairing impulse control and emotional regulation (Meshi et al., 2019).
- **Psychiatric:** Heavy smartphone use correlates significantly with depression (OR 1.28), anxiety (OR 1.27), and sleep disorders in adolescents and young adults (Twenge et al., 2018; Scott et al., 2019).
- **Cognitive:** Frequent task-switching driven by notifications reduces deep work capacity, increases cognitive load, and impairs sustained attention — measurable even when phones are merely visible (Ward et al., 2017).
- **Social:** "Technoference" — technology interference in face-to-face interactions — degrades relationship quality, parenting attunement, and real-world social skill development (McDaniel & Radesky, 2018).

### Why Existing Solutions Fail

App-based screen time limits fail because they require willpower at the exact moment willpower is most depleted. Cold-turkey digital detoxes produce rebound hyperconsumption. Mindfulness apps paradoxically add to screen time. The missing ingredient in most interventions is **habit restructuring** — replacing the psychological function served by compulsive tech use (stress relief, boredom escape, social validation) with healthier behavioral substitutes — combined with the **motivational scaffolding** that sustains change through the neuroplastic consolidation period (approximately 21–66 days).

---

## Target Users & Use Cases

### Primary Users

| User Type | Profile | Trigger Example |
|-----------|---------|-----------------|
| Heavy social media user | 18–35 adult, 5+ hours/day Instagram/TikTok, reports FOMO, anxiety | "I spend 6 hours a day on TikTok and feel terrible about it — help me cut down" |
| Burnout professional | 30–50, constant work messaging, blurred work-life boundaries, chronic fatigue | "I can't stop checking Slack even at 11pm. I haven't read a book in 2 years" |
| Parent managing child screen time | Parent of 8–16 year old, concerned about gaming/YouTube overuse | "My 12-year-old throws tantrums when I take away the iPad — what's the right approach?" |
| Gaming addict | Typically male, 16–30, 8+ hours gaming daily, neglecting responsibilities | "I failed two classes because I was gaming all night. I want to quit but can't" |
| Post-detox relapse user | Previously attempted detox, reverted within weeks | "I did a digital detox last month. It lasted 3 days. What do I do differently?" |

### Out of Scope

- Clinical treatment of diagnosed Internet Gaming Disorder (ICD-11 6C51) — refer to licensed therapist
- Child and adolescent psychiatric assessment — refer to pediatric mental health
- Workplace policy design (covered by separate skill)

---

## Harness Architecture

```
USER INPUT
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 0 — SAFETY GATE                                          │
│  sub-safety-screener                                            │
│  • Bergen Social Media Addiction Scale (BSMAS)                  │
│  • PHQ-2 depression screen                                      │
│  • GAD-2 anxiety screen                                         │
│  • Suicidal ideation check (Columbia Protocol C-SSRS lite)      │
│  ↓ PASS: continue  |  FLAG: emit referral + stop                │
└─────────────────────────────────────────────────────────────────┘
    │ PASS
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 1 — PROFILE INTAKE                                       │
│  sub-profile-intake                                             │
│  • Daily screen time (by device, by app category)               │
│  • High-risk apps & usage patterns                              │
│  • Behavioral triggers (stress, boredom, social cues)           │
│  • Impact assessment (sleep, relationships, work/study)         │
│  • Change readiness (Motivational Interviewing stage)           │
│  • Goals and constraints                                        │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 2 — ADDICTION PROFILE ANALYSIS (main harness)           │
│  • Classify addiction severity (mild / moderate / severe)       │
│  • Map trigger → behavior → reward chains (CBT ABC model)       │
│  • Identify core psychological function of tech use             │
│  • Score against Fogg Behavior Model (motivation × ability)     │
│  • Cross-reference SECOND-KNOWLEDGE-BRAIN + live research       │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 3 — FRAMEWORK SELECTION (main harness)                   │
│  • Select primary framework (CBT / ACT / Tiny Habits / MI mix)  │
│  • Justify selection based on severity + user profile           │
│  • Load relevant protocols from SECOND-KNOWLEDGE-BRAIN          │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 4 — DETOX ROADMAP GENERATION                             │
│  sub-detox-roadmap                                              │
│  • 8-week phased screen-time reduction schedule                 │
│  • Per-app daily time budgets                                   │
│  • Replacement activity library (by trigger type)              │
│  • Phone-free zones and times                                   │
│  • Weekly checkpoint structure                                  │
│  • Relapse prevention plan                                      │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 5 — HABIT TRACKING SETUP                                 │
│  sub-habit-tracker                                              │
│  • Weekly micro-goal calendar                                   │
│  • Progress scoring rubric                                      │
│  • Relapse detection triggers                                   │
│  • Adjustment protocol on relapse                               │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│  STAGE 6 — QUALITY GATE REVIEW (main harness)                   │
│  • All claims cited to evidence tier ≥ 3                        │
│  • Safety screener confirmed passed                             │
│  • No professional-scope content present                        │
│  • Roadmap is personalized (not generic)                        │
│  • 5-item output checklist complete                             │
└─────────────────────────────────────────────────────────────────┘
    │
    ▼
FINAL DELIVERABLE
  • Executive Summary (severity, primary pattern, recommended framework)
  • 8-Week Digital Detox Roadmap (phased, personalized)
  • Weekly Micro-Goal Calendar (Weeks 1–8)
  • Replacement Activity Toolkit (matched to user's triggers)
  • Relapse Prevention Protocol
  • Resource List (apps, books, support communities)
```

---

## Full Sub-Skill Catalog

### 1. `sub-profile-intake`
- **Purpose:** Systematically gather all data needed for personalized plan generation
- **Inputs:** User self-report (conversational or structured questionnaire)
- **Outputs:** Structured profile JSON: `{daily_screen_time, device_list, high_risk_apps, trigger_map, impact_scores, mi_stage, goals}`
- **Tools:** Read (questionnaire templates), Write (profile document)
- **Quality gate:** All 6 data domains completed; missing fields flagged for follow-up

### 2. `sub-safety-screener`
- **Purpose:** Screen for clinical severity thresholds that require professional referral before AI coaching can proceed
- **Inputs:** User responses to BSMAS, PHQ-2, GAD-2, C-SSRS lite prompts
- **Outputs:** Safety verdict: `PASS` (continue) | `REFER` (stop + emit referral message) | `URGENT` (crisis resources + stop)
- **Tools:** Read (screening instrument templates)
- **Quality gate:** All four screening instruments completed; no skipped items
- **Special logic:** Any score on C-SSRS item 1 → URGENT. BSMAS ≥ 19 + PHQ-2 ≥ 3 → REFER. BSMAS ≥ 19 alone → note elevated risk, continue with enhanced monitoring

### 3. `sub-detox-roadmap`
- **Purpose:** Generate a phased, evidence-based 8-week digital detox plan
- **Inputs:** Profile from sub-profile-intake, framework selection, SECOND-KNOWLEDGE-BRAIN protocols
- **Outputs:** Full 8-week roadmap document with weekly targets, daily time budgets, replacement activities, and checkpoint prompts
- **Tools:** Read (SECOND-KNOWLEDGE-BRAIN, framework templates), Write (roadmap document)
- **Quality gate:** Each week has: (a) measurable screen-time target, (b) at least 2 replacement activities, (c) one accountability checkpoint

### 4. `sub-habit-tracker`
- **Purpose:** Enable ongoing progress tracking, relapse detection, and plan adaptation
- **Inputs:** Weekly self-report of actual vs. target screen time, streak data, subjective wellbeing ratings
- **Outputs:** Weekly progress score (0–100), relapse risk flag, recommended adjustment if needed
- **Tools:** Read (prior week data), Write (updated tracking log)
- **Quality gate:** At least 4 of 7 daily data points present before weekly score is calculated; <50% data triggers data-quality warning

---

## Skill File Format Specification

All skill files (main.md and sub-*.md) use this frontmatter schema:

```yaml
---
name: <slug>                    # kebab-case, matches folder context
description: <one-line summary> # shown in /help and skill picker
safety_gate: required|optional  # "required" for all health-wellness skills
cluster: health-wellness
version: 1.0.0
---
```

Required sections in every skill file:
1. `## Role & Persona` — who Claude becomes
2. `## Workflow` — numbered steps (minimum 5 for sub-skills, 8 for main)
3. `## Tools` — explicit list of Claude Code tools used
4. `## Output Format` — exact structure of deliverable
5. `## Quality Gates` — checklist Claude must pass before output

---

## E2E Execution Flow

```
1.  User invokes: /digital-detox-habit-restructuring [optional: context]
2.  main.md activates → Claude assumes Digital Wellness Coach persona
3.  main.md calls sub-safety-screener
    3a. Claude presents BSMAS, PHQ-2, GAD-2, C-SSRS lite (4 short instruments)
    3b. Scores each instrument
    3c. If URGENT: emit crisis resources, stop. If REFER: emit referral, stop.
    3d. If PASS: log safety clearance, continue
4.  main.md calls sub-profile-intake
    4a. Claude gathers screen time data (ask for OS screen time report if available)
    4b. Maps devices, apps, categories
    4c. Elicits trigger situations via CBT ABC model prompts
    4d. Assesses life-domain impact (sleep, work, relationships, mood)
    4e. Assesses MI readiness stage (precontemplation → preparation)
    4f. Clarifies specific goals and constraints (e.g., must use phone for work)
5.  main.md: Analyze addiction profile
    5a. Classify severity: mild (BSMAS 6–12), moderate (13–18), severe (19–24)
    5b. Map 3–5 primary trigger-behavior-reward chains
    5c. Identify core psychological function (stress relief / social validation / boredom escape / FOMO / avoidance)
    5d. WebSearch for latest intervention research matching severity + profile
    5e. Cross-reference SECOND-KNOWLEDGE-BRAIN for protocol selection
6.  main.md: Select framework mix
    6a. Severe + anxiety/depression comorbidity → CBT primary + ACT secondary
    6b. Moderate, high motivation → Tiny Habits primary + MI secondary
    6c. Low motivation / contemplation stage → MI primary + psychoeducation
    6d. Gaming-specific → CBT-I adaptation + structured schedule intervention
7.  main.md calls sub-detox-roadmap
    7a. Phase 1 (Weeks 1–2): Awareness — no reduction yet, just monitoring
    7b. Phase 2 (Weeks 3–4): Restructuring — 20% reduction, introduce phone-free zones
    7c. Phase 3 (Weeks 5–6): Replacement — 40% reduction, active behavioral substitution
    7d. Phase 4 (Weeks 7–8): Consolidation — 60% reduction, identity narrative work
    7e. Generate per-app daily time budgets
    7f. Match replacement activities to each trigger type from profile
8.  main.md calls sub-habit-tracker
    8a. Generate Week 1 micro-goal calendar
    8b. Define scoring rubric for weekly check-ins
    8c. Set relapse detection thresholds (>150% of target for 3+ days = relapse flag)
    8d. Define adjustment protocol (tier-down targets, add social accountability)
9.  main.md: Quality gate check (6-item checklist)
10. main.md: Emit final professional deliverable
```

**Error handling:**
- WebSearch unavailable → fall back to SECOND-KNOWLEDGE-BRAIN, flag limitation
- User provides insufficient intake data → request minimum viable dataset before proceeding
- User discloses acute crisis mid-workflow → immediately pivot to sub-safety-screener emergency path

---

## SECOND-KNOWLEDGE-BRAIN Integration

The skill reads `SECOND-KNOWLEDGE-BRAIN.md` at Stage 2 (addiction profile analysis) and Stage 3 (framework selection) to ground protocol choices in evidence. Specific integration points:

- **Stage 2:** Cross-reference user's severity classification against published prevalence data and validated cutoff scores
- **Stage 3:** Load framework-specific behavioral protocols from the Analytical Frameworks section
- **Stage 5 (detox roadmap):** Pull replacement activity evidence from State-of-the-Art section
- **Weekly updates:** `tools/knowledge_updater.py` runs on cron to append new findings; skill reads updated entries before each session

---

## Supporting Tools Specification

### `tools/knowledge_updater.py`

- **Purpose:** Keep SECOND-KNOWLEDGE-BRAIN.md current with latest peer-reviewed research
- **Inputs:** None (reads config from script constants)
- **Outputs:** Appended entries in SECOND-KNOWLEDGE-BRAIN.md Knowledge Update Log
- **Schedule:** Weekly cron (recommended: Sunday 02:00 local time)
- **Sources:**
  - PubMed E-utilities API (free, no key required for basic use)
  - Semantic Scholar API (free)
  - CrossRef API (DOI resolution)
- **Search queries:** `digital addiction[MeSH]`, `screen time mental health`, `social media dopamine reward`, `CBT smartphone intervention`, `problematic internet use treatment`, `digital detox RCT`
- **Scoring:** recency_score (1/log(days_since_pub+1)) × relevance_score (keyword hit density) → top 20 per run
- **Deduplication:** SHA-256 hash of DOI (or URL if no DOI); skip if hash in seen_hashes set
- **Append format:** Markdown table row + full citation block

---

## Quality Gates

Before final output is emitted, ALL of the following must be true:

1. **Safety clearance logged:** sub-safety-screener returned PASS verdict — recorded in session log
2. **Profile completeness:** All 6 intake domains have responses (no silent gaps)
3. **Evidence grounding:** All intervention recommendations cite at least one source with evidence tier ≥ 3 (RCT, cohort study, or systematic review)
4. **Personalization verified:** Roadmap references user's specific apps, triggers, and goals — not generic template language
5. **Professional scope respected:** No content that constitutes clinical diagnosis, prescription, or therapy — appropriate language ("this plan supports habit change; it is not a substitute for professional mental health care") included
6. **Framework justification present:** The chosen framework mix is explicitly justified in the report based on the user's profile

---

## Test Scenarios

See `tests/test-scenarios.md` for full scenario specifications.

**Summary:**
1. Heavy TikTok user (6h/day, moderate severity, high motivation)
2. Parent seeking child screen-time plan (12-year-old, iPad/YouTube)
3. Burnout professional (constant Slack/email, work-life boundary failure)
4. Gaming addict (severe, IGD criteria met, low motivation)
5. Post-detox relapse (previously attempted, failed at day 3)
6. Edge case: user already using app-based limits but still over-consuming

---

## Key Design Decisions

1. **Safety-first architecture:** The safety screener is the unconditional first step — no profile data is even gathered before it completes. This prevents the risk of CBT prompts inadvertently intensifying distress in a user in crisis.

2. **Severity-stratified framework selection:** Mild/moderate cases get Tiny Habits + MI (lower burden, higher completion rates); severe cases get CBT/ACT (clinically validated for behavioral addictions). One-size-fits-all approaches have poor adherence.

3. **Phased reduction over cold-turkey:** Research consistently shows that abrupt cessation produces rebound hyperconsumption and higher relapse rates than gradual reduction. The 8-week phased model reflects this evidence.

4. **Replacement activity matching by trigger type:** The key to sustained behavior change is meeting the underlying psychological need with a healthier behavior. Generic "go for a walk" advice fails; trigger-matched alternatives (e.g., stress → physical activity OR breathing exercise; boredom → pre-selected reading list) succeed.

5. **MI readiness staging:** Users in precontemplation or contemplation stages receive psychoeducation and motivational enhancement before any action planning — pushing a plan onto an unmotivated user is counterproductive.

6. **Identity narrative work in Phase 4:** B.J. Fogg and James Clear's research converge on identity-level change as the predictor of long-term habit maintenance. Week 7–8 explicitly addresses "I am someone who uses technology intentionally" identity construction.

7. **Crawl4ai knowledge pipeline:** The domain moves fast (new social media platforms, new neuroimaging findings, evolving DSM/ICD criteria). A static knowledge base would become outdated within months. Weekly crawl ensures the skill stays current.
