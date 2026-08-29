# Syed Mohammed Yaseen

**I build systems that have to justify their own output.** A model that says
"malignant" should show which region convinced it. A retrieval system that
answers should cite the passage — and refuse when the corpus cannot support an
answer. Most of my work sits on that line between a prediction and a decision
someone can actually act on.

Computer Science · Presidency University, Bengaluru

---

## Skills

**Machine learning**
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

Convolutional networks for medical imaging · Grad-CAM and interpretability ·
reinforcement learning (Q-learning) · model evaluation and ablation

**Language and retrieval**
![Transformers](https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![FAISS](https://img.shields.io/badge/FAISS-0467DF?style=flat-square&logo=meta&logoColor=white)
![spaCy](https://img.shields.io/badge/NLP-09A3D5?style=flat-square&logo=spacy&logoColor=white)

Sentence embeddings and semantic search · knowledge-graph extraction ·
retrieval-augmented generation · BM25 and rank fusion

**Backend and data**
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

REST API design · document and relational stores · containerised deployment ·
WSGI services

---

## Selected work, and the calls behind it

### [Graph-Augmented Retrieval](https://github.com/Yaseen-2004/Graph-Augmented-Retrieval)
Extracts a knowledge graph from plain prose, then answers with citations it
re-checks against their own sources.

| | |
|---|---|
| **Problem** | Retrieval systems answer confidently whether or not the corpus supports them. |
| **Decision** | Every claim carries a citation, and an audit re-measures each claim against the passage it cites. A relevance floor makes refusal a real output. |
| **Trade-off** | The system answers fewer questions. That is the point — a wrong answer costs more than a missing one. |
| **Held to it** | An ablation study I ran on it argues *against* my own use of rank fusion. It stayed in the README. |

### [OASIS-AI](https://github.com/Yaseen-2004/Oasis-AI-)
Diagnostic support across X-ray, CT and MRI, with a clinical report generator
on top of the classifier.

| | |
|---|---|
| **Problem** | A classification alone is not usable by a clinician. |
| **Decision** | Ship the report generator as part of the system, not as a later addition. |
| **Trade-off** | More surface to maintain, in exchange for output a professional can actually read. |

### [CT Classification with Grad-CAM](https://github.com/Yaseen-2004/Deep-Technique-used-for-Classifying-CT-image-for-Accurate-Disease-and-Early-Detection-of-Disease)
Classifies CT scans as normal, benign or malignant and shows which regions
drove the decision.

| | |
|---|---|
| **Problem** | In diagnosis, an unexplained prediction is not evidence. |
| **Decision** | Treat interpretability as part of the output rather than a debugging aid. |
| **Trade-off** | Grad-CAM adds cost per inference and can expose a model attending to the wrong region — which is exactly why it is worth having. |

### [Dungeon-AI](https://github.com/Yaseen-2004/Dungeon-AI)
A Q-learning agent acting as Dungeon Master, tuning difficulty in real time.

| | |
|---|---|
| **Problem** | Rule-based difficulty either bores strong players or defeats weak ones. |
| **Decision** | Reinforcement learning over hand-tuned rules, so the system adapts per player. |
| **Trade-off** | Behaviour is harder to predict and to test than a rule table. |

### [Movie Dialog System](https://github.com/Yaseen-2004/Movie-Dialog-System)
Recommends films by the meaning of a query rather than its keywords.

| | |
|---|---|
| **Problem** | Keyword search fails when a user describes a film instead of naming it. |
| **Decision** | Sentence-Transformer embeddings with FAISS over the Cornell Movie-Dialogs Corpus. |
| **Trade-off** | Loses exact-title matching, which lexical search handles better — the reason my later work fuses both. |

### [Student Essentials E-Commerce](https://github.com/Yaseen-2004/E-commerce-site)
Spring Boot and MongoDB storefront with categories, cart and orders.

| | |
|---|---|
| **Problem** | Not everything needs a model. |
| **Decision** | Plain REST services and a document store, chosen for a catalogue whose shape changes often. |
| **Trade-off** | Gives up relational guarantees for schema flexibility. |

---

## How I work

- **Measure before claiming.** Every quality claim in my retrieval project has a
  number behind it, produced by an evaluation harness written before the
  improvements it scores.
- **Keep the negative results.** The ablation that contradicts my own
  architecture is in the README, next to the results that flatter it.
- **Degrade, don't fail.** Optional dependencies — trained encoders, GPUs,
  hosted models — are detected at runtime, and every one of them has a working
  fallback.
- **State the limits.** The published write-ups say plainly which components are
  unverified and which corpora are too small to generalise from.

---

<div align="left">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Yaseen-2004)

</div>
