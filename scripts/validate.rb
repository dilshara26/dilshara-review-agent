#!/usr/bin/env ruby
# Offline checks for this skills-only Agent Plugins 1.0.0 package.
require 'json'
require 'yaml'
require 'pathname'

ROOT = Pathname.new(__dir__).parent.realpath
SCHEMA = 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'.freeze

def require_check(condition, message)
  abort "FAIL: #{message}" unless condition
end

def inside_root(path)
  resolved = Pathname.new(path).realpath
  require_check(resolved == ROOT || resolved.to_s.start_with?(ROOT.to_s + '/'), "path escapes plugin: #{path}")
  resolved
end

manifest = JSON.parse(ROOT.join('plugin.json').read)
require_check(manifest.is_a?(Hash), 'manifest must be an object')
allowed = %w[$schema name version description author homepage repository license keywords extensions]
require_check((manifest.keys - allowed).empty?, 'unknown manifest fields')
require_check(manifest['$schema'] == SCHEMA, 'unexpected Agent Plugins schema')
name = manifest['name']
require_check(name.is_a?(String) && name.length.between?(1, 64) && name.match?(/\A[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?\z/) && !name.include?('--') && !name.include?('..'), 'invalid plugin name')
%w[version description homepage repository license].each do |field|
  require_check(!manifest.key?(field) || manifest[field].is_a?(String), "#{field} must be a string")
end
if manifest.key?('author')
  author = manifest['author']
  require_check(author.is_a?(Hash) && (author.keys - %w[name email url]).empty? && author.values.all? { |v| v.is_a?(String) }, 'invalid author')
end
if manifest.key?('keywords')
  require_check(manifest['keywords'].is_a?(Array) && manifest['keywords'].all? { |v| v.is_a?(String) }, 'invalid keywords')
end
extensions = manifest.fetch('extensions', {})
require_check(extensions.is_a?(Hash), 'extensions must be an object')
extensions.each do |namespace, settings|
  require_check(namespace.match?(/\A[a-z0-9-]+(?:\.[a-z0-9-]+)+\z/) && settings.is_a?(Hash), 'invalid extension namespace or value')
end

skills_root = inside_root(ROOT.join('skills'))
require_check(skills_root.directory?, 'skills must be a directory')
skills = skills_root.children.select { |dir| dir.directory? && dir.join('SKILL.md').file? }.sort
expected_skills = %w[dilshara-review dilshara-tone dilshara-reasoning dilshara-review-voice dilshara-calibration dilshara-video-review dilshara-graphic-review].sort
require_check(skills.map { |dir| dir.basename.to_s }.sort == expected_skills, 'expected the master runner and six feature skills')
skills.each do |dir|
  path = inside_root(dir.join('SKILL.md'))
  text = path.read
  match = text.match(/\A---\n(.*?)\n---\n/m)
  require_check(!match.nil?, "missing YAML frontmatter: #{dir.basename}")
  metadata = YAML.safe_load(match[1])
  require_check(metadata.is_a?(Hash) && metadata.keys.sort == %w[description name], "unexpected skill fields: #{dir.basename}")
  skill_name = metadata['name']
  require_check(skill_name.is_a?(String) && skill_name.length.between?(1, 64) && skill_name.match?(/\A[a-z0-9]+(?:-[a-z0-9]+)*\z/) && skill_name == dir.basename.to_s, "invalid skill name: #{dir.basename}")
  description = metadata['description']
  require_check(description.is_a?(String) && description.strip.length.between?(1, 1024), "invalid skill description: #{skill_name}")
  require_check(text.lines.count < 500 && !text.include?('[TODO:'), "unfinished or oversized skill: #{skill_name}")
  require_check(text.match?(/^#\s+\S/), "missing skill heading: #{skill_name}")
  ui = YAML.safe_load(inside_root(dir.join('agents/openai.yaml')).read)
  interface = ui.fetch('interface')
  require_check(interface['short_description'].is_a?(String) && interface['short_description'].length.between?(25, 64), "invalid UI description: #{skill_name}")
  require_check(interface['default_prompt'].include?('$' + skill_name), "missing invocation in prompt: #{skill_name}")
  require_check(ui.dig('policy', 'allow_implicit_invocation') == (skill_name == 'dilshara-review'), "incorrect invocation policy: #{skill_name}")
  puts "PASS skill: #{skill_name}"
end

# Resolve every actual Markdown link, including cross-skill routes, within this package.
Dir.glob(ROOT.join('**/*.md').to_s).each do |path|
  inside_root(path)
  File.read(path).scan(/\[[^\]]*\]\(([^)]+)\)/).flatten.each do |target|
    next if target.start_with?('https://', 'http://', '#')
    relative = target.split('#', 2).first
    inside_root(File.expand_path(relative, File.dirname(path)))
  end
end
Dir.glob(ROOT.join('**/*').to_s, File::FNM_DOTMATCH).each do |path|
  next if path.include?('/.git/') || %w[. ..].include?(File.basename(path))
  inside_root(path) if File.symlink?(path)
end

catalog = JSON.parse(ROOT.join('.agents/plugins/marketplace.json').read)
entry = catalog.fetch('plugins').find { |plugin| plugin['name'] == name }
require_check(!entry.nil?, 'missing marketplace entry')
source = entry.fetch('source')
require_check(source['source'] == 'local' && source['path'].start_with?('./'), 'invalid marketplace source')
require_check(inside_root(ROOT.join(source['path'])) == ROOT, 'marketplace points to a different plugin')
require_check(entry.dig('policy', 'installation') == 'AVAILABLE' && entry.dig('policy', 'authentication') == 'ON_INSTALL' && entry['category'] == 'Productivity', 'invalid marketplace policy')
require_check(!ROOT.join('mcp.json').exist?, 'this skills-only package must not acquire an unreviewed MCP configuration')
puts 'PASS portable manifest, package containment, references, UI metadata and marketplace'
