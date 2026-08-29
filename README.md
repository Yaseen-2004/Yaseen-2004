<div align="center">

<img src="constellation.svg" alt="A rotating three-dimensional constellation of my repositories, positioned on a sphere and joined where they share a language" width="100%">

</div>

# Syed Mohammed Yaseen

I build systems that make a decision and then have to justify it — medical imaging models that show which region drove the diagnosis, retrieval that cites its sources and refuses what it cannot support, agents that adapt instead of following a script.

12 public repositories. **Python** (6) · **Java** (1) · **CSS** (1).

---

## Selected work

### [Graph Augmented Retrieval](https://github.com/Yaseen-2004/Graph-Augmented-Retrieval)
`Knowledge graphs · retrieval · evaluation`

Extracts a knowledge graph from plain prose, answers with citations it re-checks against their own sources, and refuses what the corpus cannot support. Ships an ablation study that argues against its own use of rank fusion.

### [Oasis AI](https://github.com/Yaseen-2004/Oasis-AI-)
`Medical imaging · CNNs`

End-to-end platform for diagnosing conditions from X-ray, CT and MRI imaging, with a clinical report generator on top of the classifier.

### [CT Classification with Grad-CAM](https://github.com/Yaseen-2004/Deep-Technique-used-for-Classifying-CT-image-for-Accurate-Disease-and-Early-Detection-of-Disease)
`Explainable AI · Grad-CAM`

Classifies CT scans as normal, benign or malignant, and uses Grad-CAM to show which regions drove the decision — interpretability as part of the diagnosis, not an afterthought.

### [Dungeon AI](https://github.com/Yaseen-2004/Dungeon-AI)
`Reinforcement learning`

A Q-learning agent acting as Dungeon Master, adjusting difficulty in real time instead of following static rules.

### [Movie Dialog System](https://github.com/Yaseen-2004/Movie-Dialog-System)
`Semantic search · embeddings`

Recommends films by the meaning of a query rather than its keywords, matching against the Cornell Movie-Dialogs Corpus with Sentence Transformers and FAISS.

### [E commerce site](https://github.com/Yaseen-2004/E-commerce-site)
`Spring Boot · MongoDB`

A REST-backed storefront with categories, cart and orders — the one here that is plain, careful backend engineering.

---

## How the picture is made

The constellation above is not a stock graphic. Each node is one of my repositories, placed on a Fibonacci sphere and sized by how much is in it; an edge joins two repositories that share a language, so the shape is a fact about the work rather than decoration.

GitHub renders no JavaScript in a README, so the rotation is not a live scene — the perspective projection is computed for 72 frames and written out as SMIL keyframes. Nodes nearer the camera genuinely sweep wider, draw larger and sit brighter, because the depth is real; it is simply resolved ahead of time. No script, no external service, one file.

Regenerate it whenever the repositories change:

```bash
python make_svg.py    # reads profile_repos.json from the GitHub API
```

---

<div align="center">

*Currently most interested in systems that can be checked — where the output carries the evidence for itself.*

</div>
