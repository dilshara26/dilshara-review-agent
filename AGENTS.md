# Working on this plugin

Keep the root manifest conformant to Agent Plugins 1.0.0. Put each feature in an immediate child of `skills/` with valid Agent Skills frontmatter. Load modules through the master runner; preserve progressive disclosure.

Keep all package references within the plugin root. Do not add real-person mappings or relationship details for the private tone marker. Preserve both tone modes and evidence-based reasoning. Do not silently change the default master heading.

After changes, run `ruby scripts/validate.rb` and `python3 -m unittest discover -s tests -v`. Return readable links to changed Markdown files. Distinguish repository publication, local availability and actual plugin installation.
