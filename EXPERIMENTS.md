# Retrieval Experiments

## Experiment 1 — Chunk Size

### Chunk Size = 300

Observation:

- More chunks created
- Better retrieval precision
- Some context lost across chunks

---

### Chunk Size = 400

Observation:

- Good balance between context and precision
- Most relevant chunks retrieved

---

### Chunk Size = 600

Observation:

- Larger chunks preserved more context
- Slight increase in irrelevant information

---

## Experiment 2 — Chunk Overlap

### Overlap = 50

Observation:

Reduced redundancy but occasionally lost context.

### Overlap = 100

Observation:

Provided a good balance between context preservation and redundancy.

### Overlap = 150

Observation:

Preserved context well but increased duplicate information.

---

## Experiment 3 — Top-K

### Top-K = 3

Observation:

Most relevant chunks retrieved with minimal noise.

### Top-K = 5

Observation:

Improved recall but introduced slightly more irrelevant chunks.

### Top-K = 10

Observation:

Higher recall but many unrelated chunks appeared.

---

## Conclusion

The best configuration for this dataset was:

- Chunk Size: 400
- Chunk Overlap: 100
- Top-K: 3

This configuration produced the best balance between retrieval precision and contextual relevance.