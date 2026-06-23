# 🧠 Digital Detox & Tech Habit Restructuring Agent Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Status: Production Ready](https://img.shields.io/badge/status-production%20ready-brightgreen.svg)](https://github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill)
[![Version 1.0.0](https://img.shields.io/badge/version-1.0.0-orange.svg)](https://github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill/releases)

> Evidence-based digital detox coaching powered by CBT, ACT, and dopamine science — delivering personalized 8-week screen-time reduction roadmaps

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Installation](#-installation)
- [Usage](#-usage)
- [Architecture](#-architecture)
- [Clinical Frameworks](#-clinical-frameworks)
- [Safety & Ethics](#-safety--ethics)
- [Documentation](#-documentation)
- [Testing](#-testing)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#acknowledgments)

---

## 🎯 Overview

Modern digital platforms are engineered with a single optimization objective: maximize time-on-app. They exploit **variable-ratio reinforcement schedules** — the same neurological mechanism that makes slot machines addictive — creating dopamine-driven loops that compromise attention, sleep, relationships, and mental wellbeing.

**Skill #229: Digital Detox & Tech Habit Restructuring** addresses this crisis with an evidence-based, clinically-grounded approach that combines:

- **Cognitive Behavioral Therapy (CBT)** — Thought records and behavioral experiments
- **Acceptance & Commitment Therapy (ACT)** — Defusion and values clarification
- **Motivational Interviewing (MI)** — Stages of change and ambivalence resolution
- **Fogg Behavior Model** — Tiny Habits for sustainable behavior change
- **Behavioral Neuroscience** — Dopamine education and reward system understanding

Unlike screen-time apps that fail at the moment willpower is most depleted, or cold-turkey detoxes that produce rebound hyperconsumption, this skill delivers **habit restructuring** — replacing the psychological function served by compulsive tech use with healthier behavioral substitutes.

---

## ✨ Features

### 🧬 Clinical Safety Gate
- **BSMAS** (Bergen Social Media Addiction Scale) — 6-item validated assessment
- **PHQ-2** depression screen and **GAD-2** anxiety screen
- **C-SSRS lite** suicidal ideation screening
- Three-tier routing: **PASS** → coaching, **REFER** → warm therapy handoff, **URGENT** → crisis resources

### 📊 6-Domain Profile Intake
1. Device and app inventory with time estimates
2. Screen time patterns by context and time-of-day
3. Behavioral trigger mapping (CBT ABC model)
4. Life-domain impact assessment (sleep, work, relationships, mood, health)
5. Motivational readiness (Prochaska stages of change)
6. Goals, constraints, and preferences

### 🗓️ 8-Week Phased Detox Roadmap
- **Phase 1 (Weeks 1-2):** Monitoring-only — build self-awareness, establish baseline
- **Phase 2 (Weeks 3-4):** Restructuring — 20% reduction, introduce phone-free zones
- **Phase 3 (Weeks 5-6):** Replacement — 40% reduction, active behavioral substitution
- **Phase 4 (Weeks 7-8):** Consolidation — 60% reduction, identity-level change

Each week includes:
- Measurable screen-time target (total and per-app)
- Environmental change (friction increase)
- Tiny Habit recipe (Anchor → Behavior → Celebration)
- Trigger-matched replacement activity
- CBT/ACT cognitive exercise
- Weekly accountability checkpoint
- Relapse escalation threshold

### 📈 Progress Tracking & Relapse Prevention
- Weekly scoring rubric (40% adherence, 30% habit streak, 30% wellbeing)
- Relapse detection algorithm (>150% target for 3+ consecutive days)
- Three-tier adjustment protocol (soft/medium/full reset)
- Long-term maintenance mode with bi-weekly check-ins

### 🧠 Knowledge Base with Auto-Updates
- Seeded with 14 foundational research papers
- Automated weekly crawling of PubMed and Semantic Scholar
- Relevance scoring (recency, keyword density, citation count)
- SHA-256 deduplication to prevent duplicates
- Continuous integration of latest digital addiction research

---

## 🚀 How It Works

```
┌─────────────────────────────────────────────────────────────┐
│  STEP 1: Safety Screener (REQUIRED)                         │
│  • BSMAS, PHQ-2, GAD-2, C-SSRS                               │
│  • Routes: PASS → continue, REFER → therapy, URGENT → crisis │
└─────────────────────────────────────────────────────────────┘
                           │ PASS
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  STEP 2: Profile Intake                                     │
│  • 6-domain structured questionnaire                        │
│  • Trigger-behavior-reward mapping (CBT ABC model)           │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  STEP 3: Addiction Profile Analysis                         │
│  • Severity classification (Mild/Moderate/Severe)           │
│  • Framework selection (CBT/ACT/MI/Tiny Habits)            │
│  • Evidence research (live + knowledge base)               │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  STEP 4: Personalized 8-Week Roadmap                         │
│  • Phased reduction targets (20% → 40% → 60%)               │
│  • Per-app time budgets                                     │
│  • Replacement activities matched to triggers               │
│  • Phone-free zones and environmental design                │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  STEP 5: Habit Tracking Setup                                │
│  • Weekly micro-goal calendar                               │
│  • Progress scoring and relapse detection                   │
│  • Accountability structure                                 │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  FINAL DELIVERABLE                                          │
│  • Professional Digital Detox Plan                          │
│  • Executive summary + roadmap                              │
│  • Replacement activity toolkit                             │
│  • Relapse prevention protocol                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 📦 Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package installer)

### Clone the Repository

```bash
git clone https://github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill.git
cd digital-detox-habit-restructuring-agent-skill
```

### Install Python Dependencies

For the knowledge updater tool:

```bash
pip install requests beautifulsoup4 lxml
```

### Verify Installation

```bash
python tools/knowledge_updater.py --help
```

---

## 🎮 Usage

### Using the Skill

Invoke the skill through your AI platform's skill system:

```
/digital-detox-habit-restructuring
```

The skill will:
1. Run the safety screener (mandatory)
2. Guide you through profile intake
3. Generate your personalized 8-week roadmap
4. Set up progress tracking

### Running the Knowledge Updater

Update the knowledge base with latest research:

```bash
# Dry run (preview without writing)
python tools/knowledge_updater.py --dry-run

# Full update
python tools/knowledge_updater.py

# Force update (skip 7-day wait)
python tools/knowledge_updater.py --force

# Custom max results
python tools/knowledge_updater.py --max-results 20
```

### Schedule Automatic Updates

**Linux/Mac (cron):**
```bash
# Edit crontab
crontab -e

# Add weekly run (Sunday 2am)
0 2 * * 0 /usr/bin/python3 /path/to/tools/knowledge_updater.py
```

**Windows (Task Scheduler):**
1. Open Task Scheduler
2. Create Basic Task
3. Trigger: Weekly on Sunday at 2:00 AM
4. Action: Start a program
   - Program: `python`
   - Arguments: `C:\path\to\tools\knowledge_updater.py`

---

## 🏗️ Architecture

```
digital-detox-habit-restructuring/
├── README.md                           # This file
├── LICENSE                             # MIT License
├── CLAUDE.md                           # Skill identity
├── PROJECT-detail.md                   # Technical specification
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md  # Development tracking
├── COMPLETION-SUMMARY.md               # Project completion report
├── SECOND-KNOWLEDGE-BRAIN.md           # Domain knowledge base
│
├── skills/                             # Core skill implementations
│   ├── main.md                         # Digital Wellness Coach harness
│   ├── sub-safety-screener.md          # Clinical safety screening
│   ├── sub-profile-intake.md           # 6-domain intake questionnaire
│   ├── sub-detox-roadmap.md            # 8-week detox plan generator
│   └── sub-habit-tracker.md            # Progress tracking & relapse detection
│
├── tools/                              # Supporting utilities
│   └── knowledge_updater.py            # PubMed/S2 crawler (686 lines)
│
└── tests/                              # Test scenarios
    └── test-scenarios.md               # 6 comprehensive test cases
```

### Component Overview

| Component | Lines | Purpose |
|-----------|-------|---------|
| `main.md` | 273 | Orchestrates full workflow, framework selection |
| `sub-safety-screener.md` | 215 | BSMAS/PHQ-2/GAD-2/C-SSRS screening + routing |
| `sub-profile-intake.md` | 241 | 6-domain structured intake |
| `sub-detox-roadmap.md` | 339 | 8-week phased plan generation |
| `sub-habit-tracker.md` | 286 | Weekly scoring + relapse detection |
| `knowledge_updater.py` | 686 | PubMed/S2 crawling + relevance scoring |

---

## 🧬 Clinical Frameworks

### Cognitive Behavioral Therapy (CBT)

**Core Model:** Thoughts → Emotions → Behaviors

**Techniques Applied:**
- Thought records for automatic thoughts triggering device use
- Behavioral experiments testing FOMO predictions
- Stimulus control (environmental redesign)
- Cognitive restructuring of maladaptive tech beliefs

**Evidence:** Strong — Multiple RCTs support CBT efficacy for digital addiction (Winkler et al., 2013)

### Acceptance & Commitment Therapy (ACT)

**Core Processes:** Acceptance, Defusion, Present-Moment Awareness, Self-as-Context, Values, Committed Action

**Techniques Applied:**
- Defusion from "I must check my phone" thoughts
- Values clarification (what matters more than screen time?)
- Urge surfing (watching urges rise and fall without acting)
- Committed action toward values-aligned behaviors

**Evidence:** Emerging — Fewer RCTs than CBT but promising (Hayes et al., 2006)

### Motivational Interviewing (MI)

**Core Model:** People change when ready, willing, and able

**Stages of Change (Prochaska & DiClemente):**
1. Precontemplation — Not considering change
2. Contemplation — Aware, ambivalent
3. Preparation — Planning to change
4. Action — Actively changing
5. Maintenance — Sustaining change
6. Relapse — Returned to old behavior

**Techniques Applied:**
- OARS (Open questions, Affirmations, Reflective listening, Summaries)
- Decisional balance (pros/cons exploration)
- Change talk elicitation
- Rolling with resistance

### Fogg Behavior Model (FBM)

**Core Formula:** B = MAP (Behavior = Motivation × Ability × Prompt)

**Tiny Habits Recipe:**
1. **Anchor:** "After I [existing habit]..."
2. **Behavior:** "...I will [micro-habit]..."
3. **Celebration:** "...and I tell myself [positive affirmation]"

**Applications:**
- Reduce motivation (delay reward, turn off notifications)
- Reduce ability (increase friction, delete apps, grayscale)
- Disrupt prompts (phone not visible, app icons moved)
- Anchor new habits to existing behaviors

**Evidence:** Strong — Fogg (2020) foundational work on habit formation

### COM-B Model

**Three Behavioral Drivers:**
- **Capability:** Physical/psychological capacity (knowledge, skills, self-efficacy)
- **Opportunity:** Physical/social factors (environment, norms)
- **Motivation:** Reflective/plans and automatic/habits, emotions

**Application:** Identify primary barrier and intervene accordingly

---

## 🛡️ Safety & Ethics

### Clinical Safety Gate

**MANDATORY:** The safety screener runs BEFORE any coaching begins.

**Routing Logic:**
- **URGENT:** Active suicidal ideation → Crisis resources immediately
- **REFER:** BSMAS ≥19 + PHQ-2 ≥3 OR BSMAS ≥19 + GAD-2 ≥3 → Warm therapy referral
- **ELEVATED RISK:** Below REFER threshold but clinical concern → Enhanced monitoring
- **PASS:** No clinical concerns → Proceed with coaching

### Crisis Resources

**Immediate Crisis:**
- **Crisis Text Line:** Text HOME to 741741 (US/UK/Canada/Ireland)
- **International Association for Suicide Prevention:** [iasp.info](https://www.iasp.info/resources/Crisis_Centres/)
- **Befrienders Worldwide:** [befrienders.org](https://befrienders.org)
- **Emergency:** 911 / 999 / 112

**Therapy Access:**
- **BetterHelp:** [betterhelp.com](https://betterhelp.com)
- **Talkspace:** [talkspace.com](https://talkspace.com)
- **Psychology Today Finder:** [psychologytoday.com](https://psychologytoday.com/us/therapists)
- **Open Path Collective:** (lower-cost) [openpathcollective.org](https://openpathcollective.org)

### Professional Scope

This skill provides **behavioral habit restructuring coaching**, not therapy.

**Included:**
- Psychoeducation about digital addiction and dopamine
- Personalized behavior change planning
- Habit formation and relapse prevention strategies
- Accountability and progress tracking

**NOT Included:**
- Clinical diagnosis or treatment
- Prescription or medication management
- Crisis intervention (redirected to appropriate resources)
- Treatment of severe mental health conditions (referred to professionals)

**Disclaimer Language:**
> *"This plan supports behavioral habit change and is grounded in peer-reviewed behavioral science. It is not a substitute for professional mental health care. If you are experiencing significant distress, anxiety, depression, or intrusive thoughts, please consult a licensed mental health professional."*

---

## 📚 Documentation

### Core Documentation

| Document | Description |
|----------|-------------|
| [CLAUDE.md](CLAUDE.md) | Skill identity, harness flow, tool requirements |
| [PROJECT-detail.md](PROJECT-detail.md) | Full technical specification (300+ lines) |
| [PROJECT-DEVELOPMENT-PHASE-TRACKING.md](PROJECT-DEVELOPMENT-PHASE-TRACKING.md) | Phase-by-phase development roadmap |
| [COMPLETION-SUMMARY.md](COMPLETION-SUMMARY.md) | Project completion report |

### Knowledge Base

| Document | Content |
|----------|---------|
| [SECOND-KNOWLEDGE-BRAIN.md](SECOND-KNOWLEDGE-BRAIN.md) | 14 foundational papers + frameworks + data sources |

### Test Documentation

| Document | Coverage |
|----------|----------|
| [tests/test-scenarios.md](tests/test-scenarios.md) | 6 comprehensive test scenarios |

---

## 🧪 Testing

### Test Scenarios

The project includes 6 comprehensive test scenarios:

1. **Heavy TikTok User** — Moderate severity, high motivation
2. **Parent Managing Child Screen Time** — Proxy use case
3. **Burnout Professional** — Work notification addiction
4. **Gaming Addict** — Severe, IGD + depression (tests REFER path)
5. **Post-Detox Relapse User** — Failed previous attempt
6. **App-Limit User** — Already using limits, still over-consuming

### Running Tests

Each scenario includes:
- User profile and intake data
- Expected safety verdict
- Expected profile classification
- Expected framework selection
- Expected roadmap shape
- Pass/fail criteria

Refer to `tests/test-scenarios.md` for complete test specifications.

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Contribution Guidelines

- **Code:** All Python code must follow PEP 8 style guidelines
- **Documentation:** All skill files must use standard frontmatter + 5-section format
- **Testing:** Add test scenarios for new features
- **Clinical:** Any changes to safety screening must preserve clinical thresholds
- **Evidence:** Cite peer-reviewed research for intervention recommendations

### Areas for Contribution

- Additional test scenarios
- International crisis resources
- Translation of materials
- Mobile app integration examples
- Research paper suggestions for knowledge base

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

**TL;DR:**
- ✅ Commercial use allowed
- ✅ Modification allowed
- ✅ Distribution allowed
- ✅ Private use allowed
- ⚠️ License and copyright notice required
- ❌ Liability and warranty not provided

---

## 🙏 Acknowledgments

### Research & Clinical Foundations

This skill builds upon decades of research in behavioral psychology, neuroscience, and digital addiction:

**Foundational Researchers:**
- **B.J. Fogg** — Tiny Habits and Behavior Model
- **Anna Lembke** — Dopamine Nation and pleasure-pain balance
- **Steven Hayes** — Acceptance & Commitment Therapy
- **William Miller** — Motivational Interviewing
- **Aaron Beck** — Cognitive Behavioral Therapy
- **James Prochaska** — Stages of Change model
- **Wolfram Schultz** — Dopamine reward prediction error

**Validated Assessment Tools:**
- Bergen Social Media Addiction Scale (Andreassen et al., 2012)
- PHQ-2 depression screen (Kroenke et al., 2003)
- GAD-2 anxiety screen (Kroenke et al., 2007)
- C-SSRS Columbia Protocol (Posner et al., 2011)

**Key Research Papers:**
See [SECOND-KNOWLEDGE-BRAIN.md](SECOND-KNOWLEDGE-BRAIN.md) for complete reference list of 14 foundational papers.

### Open Source Tools

Built with:
- **Python** — Programming language
- **requests** — HTTP library
- **BeautifulSoup4** — HTML parsing
- **lxml** — XML processing
- **PubMed E-utilities** — NCBI API
- **Semantic Scholar API** — Academic search

---

## 📞 Support

### Getting Help

- **Documentation:** Start with [PROJECT-detail.md](PROJECT-detail.md)
- **Issues:** Open an issue on GitHub
- **Discussions:** Use GitHub Discussions for questions

### Crisis Resources

If you or someone you know is in crisis:

- **United States:** Call or text 988 (Suicide & Crisis Lifeline)
- **United Kingdom:** Call 111 (NHS) or 116 123 (Samaritans)
- **International:** [iasp.info/resources/Crisis_Centres/](https://www.iasp.info/resources/Crisis_Centres/)
- **Emergency:** 911 / 999 / 112

---

## 🌟 Star History

If you find this project useful, please consider giving it a star ⭐

[![Star History Chart](https://api.star-history.com/svg?repos=dungnotnull/digital-detox-habit-restructuring-agent-skill&type=Date)](https://star-history.com/#dungnotnull/digital-detox-habit-restructuring-agent-skill&Date)

---

## 🔗 Links

- **Repository:** [github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill](https://github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill)
- **Issue Tracker:** [github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill/issues](https://github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill/issues)
- **Releases:** [github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill/releases](https://github.com/dungnotnull/digital-detox-habit-restructuring-agent-skill/releases)

---

<div align="center">

**Built with ❤️ for digital wellbeing**

*Evidence-based habit restructuring for the digital age*

[⬆ Back to Top](#-digital-detox--tech-habit-restructuring-agent-skill)

</div>
