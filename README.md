# Dilshara Review Agent

A portable Agent Plugins package for answering team questions and reviewing work in Dilshara's founder voice. The master runner composes six focused feature skills and loads graphic and video specialists only when relevant.

## Skills

| Skill | Responsibility |
| --- | --- |
| [dilshara-review](skills/dilshara-review/SKILL.md) | Master runner: select the mode, reason, write, and check the response. |
| [dilshara-tone](skills/dilshara-tone/SKILL.md) | Resolve the heading marker and calibrate emotional intensity. |
| [dilshara-reasoning](skills/dilshara-reasoning/SKILL.md) | Find the decision, inspect evidence, and give a concrete recommendation. |
| [dilshara-graphic-review](skills/dilshara-graphic-review/SKILL.md) | Review artwork, visual taste, hierarchy, finish and brand recall; owns the visual references and logo assets. |
| [dilshara-video-review](skills/dilshara-video-review/SKILL.md) | Review video angles, scripts and inspectable edits using approved bilingual sources, concrete mechanisms and technical judgment. |
| [dilshara-review-voice](skills/dilshara-review-voice/SKILL.md) | Write concise, conversational feedback in the selected voice. |
| [dilshara-calibration](skills/dilshara-calibration/SKILL.md) | Check factual grounding, emotional fit, brevity and usefulness. |

All skills are peers under `skills/`, which is the portable discovery location. The master runner is a normal orchestration skill, not a special manifest component. It reads feature instructions when needed and returns one answer. Loading a skill does not launch a model or execute code by itself.

## Voice configuration

The general version's master heading is `# Dilshara Review` and uses Beast mode: direct, uncensored language with aggression calibrated to actual circumstances.

For a customized warm copy, change only the master skill's first top-level heading to:

```markdown
# Dilshara Review — Codename=Warmth
```

This activates warm, respectful, conversational delivery with no swearing or anger. The master passes the chosen mode to every feature; unmarked feature headings never reset it. Case and spacing variants, and the explicitly requested `CODE NAME = WARTH` alias, are supported. A marker in this README, examples, metadata or a filename does not activate the mode. No real-person mapping is stored.

Both modes keep the same reasoning standard: clear recommendations, available facts and data, honest uncertainty, and a distinction between evidence and informed gut feeling. The tone setting remains subordinate to the user's current explicit instruction and the host's instruction hierarchy.

## Use

Install the complete plugin directory in an Agent Plugins-capable client, then invoke `dilshara-review` with a team question or work to review. Feature skills can also be invoked explicitly. Keep the package together: the master resolves features by relative paths within this plugin.

For supported Codex local marketplaces, add this repository with `codex plugin marketplace add dilshara26/dilshara-review-agent`, then install the plugin from that marketplace in the host. Adding a marketplace or cloning the repository alone does not install it. Private repository access requires your own GitHub authentication. Other clients may provide different installation flows.

The package is skills-only. It requires no MCP server, API key, background process, hooks or external messaging permissions. Optional Python and Ruby utilities are development and configuration helpers; the written review workflow itself runs through the host agent.

For video work, the package includes portable snapshots of the founder-approved scripts and [their selection boundaries](skills/dilshara-video-review/references/source-selection.md). AIE and UI/UX include only text that is both yellow-highlighted and blue. Physical AI uses the active Community 1–3 script tabs, excluding removed drafts and strikethrough cuts. Reference approval establishes creative taste, not measured ad performance or current verification of every historical claim. Personal-life context is excluded throughout.

## Validate

```bash
ruby scripts/validate.rb
python3 -m unittest discover -s tests -v
python3 skills/dilshara-tone/scripts/select_mode.py skills/dilshara-review/SKILL.md
```

The Ruby validator uses standard-library YAML and checks the portable manifest's supported field constraints, immediate skill discovery, skill naming and frontmatter, OpenAI metadata, relative reference containment, and the repository marketplace path. It is a package check, not a certification of every client implementation. Python tests cover heading detection and mode propagation.

## Extend

Add a new focused skill as `skills/<feature-name>/SKILL.md`, matching its frontmatter name to the directory. Give it a precise trigger description and add its route to the master skill. Keep feature knowledge in that feature, load references on demand, and preserve the master-selected tone through the pipeline. Add behavior cases to calibration when the new feature introduces a meaningful failure mode.

When creating or updating this package, return the updated Markdown files for review. Preserve original voice samples separately from generated examples. This package provides the communication foundation of a review agent; it does not claim a complete replica of its author's knowledge or authorize sending messages or making personnel decisions.

## Specification references

- [Agent Plugins 1.0.0 specification](https://agent-plugins.org/specification): root `plugin.json`, fixed `skills/` discovery, extension namespaces and package path containment.
- [Agent Skills specification](https://agentskills.io/specification): `SKILL.md` frontmatter, directory names and progressive disclosure.
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins): OpenAI presentation metadata under `extensions.com.openai` and local marketplace distribution.

The root portable manifest is canonical. OpenAI-specific presentation metadata is namespaced under `extensions.com.openai`. No redundant compatibility manifest or empty MCP configuration is included.
