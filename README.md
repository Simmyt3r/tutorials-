# Tutorials

A growing collection of practical, step-by-step technical tutorials, examples, and exercises.

> **Status:** Repository setup. There are currently no published lessons or runnable applications. This README describes how the tutorials will be organized as content is added.

## About this project

The goal of **Tutorials** is to help learners move from understanding a concept to using it in practice. Lessons will focus on clear explanations, reproducible steps, and hands-on exercises.

The specific topics, technologies, and learning paths will be documented as tutorials are published. Nothing in the proposed structure below should be mistaken for content that already exists.

## Learning roadmap

Start with the [Tutorial Graph](tutorial%20graph.md) for the **zero-to-specialization** curriculum, including foundational ICT, hands-on exploration and specialization prerequisites. The graph is a planning document: modules become available only after their individual lessons are written and tested.

## Getting started

Clone the repository:

```bash
git clone https://github.com/Simmyt3r/tutorials-.git
cd tutorials-
```

At present, there is nothing to install, build, or run. Once tutorials are available:

1. Browse the `tutorials/` directory for a topic.
2. Open the topic's `README.md` for objectives and prerequisites.
3. Follow the lesson, then complete its exercise.
4. Compare your results with the lesson's verification steps.

## Planned repository structure

This is a **proposed layout**, not a list of existing files:

```text
tutorials-/
├── README.md
├── tutorials/
│   └── topic-name/
│       ├── README.md       # Lesson and setup instructions
│       ├── examples/       # Working sample code
│       └── exercises/      # Practice tasks
└── assets/
    └── images/             # Shared diagrams and screenshots
```

Folders should be created only when their content is ready.

## Tutorial format

Each lesson should follow a consistent structure:

| Section | What to include |
| --- | --- |
| Overview | What the tutorial covers and why it matters |
| Learning objectives | What learners should know or be able to build |
| Prerequisites | Background knowledge, software, versions, and accounts |
| Instructions | Numbered steps with working commands and explanations |
| Exercise | A practical task the learner can attempt |
| Verification | Expected output and how to confirm success |
| Troubleshooting | Common failures and ways to resolve them |
| References | Official documentation or further reading |

**Writing principles**

- Start with the simplest working example and introduce complexity gradually.
- Use language suitable for beginners; explain unfamiliar terms.
- Show commands in code blocks and identify where they should be run.
- Keep sample code and screenshots consistent with the instructions.
- Use placeholder credentials and environment variables. **Never commit real secrets.**
- Date or version instructions when tools and APIs are likely to change.
- Avoid claiming a tutorial has been tested unless it has been tested.

## Contributing

Contributions, corrections, and new tutorials are welcome.

1. Create a descriptive branch from `main`.
2. Add your lesson to its own folder under `tutorials/`.
3. Include a tutorial README and any required sample files.
4. Test commands and examples, and check that links work.
5. Open a pull request describing the changes and verification performed.

A formal contribution guide may be introduced as the project develops.

## Roadmap

- [x] Establish the project README and content standards.
- [ ] Define initial tutorial topics and target audiences.
- [ ] Publish the first complete tutorial.
- [ ] Add sample projects, screenshots, and practical exercises.
- [ ] Add automated validation where executable examples require it.
- [ ] Organize lessons into beginner, intermediate, and advanced paths.

## License

**No license is currently specified.** Do not assume permission to reuse, modify, or redistribute this repository's content until a license is published.

---

Maintained at [Simmyt3r/tutorials-](https://github.com/Simmyt3r/tutorials-).
