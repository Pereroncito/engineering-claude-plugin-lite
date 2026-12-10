#!/usr/bin/env python3
"""Checks the plugin's files: front matter, links, the config keys the skills name, the statuses, and that nothing
private slipped in. No dependencies: python3 tests/check.py"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, 'plugins', 'pereroncito')
fails = []


def check(ok, what, detail=''):
    print(('ok    ' if ok else 'FAIL  ') + what + (f'\n      {detail}' if detail and not ok else ''))
    if not ok: fails.append(what)


def read(p):
    with open(p, encoding='utf-8') as f: return f.read()


def front(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m: return {}
    return dict((k.strip(), v.strip()) for k, _, v in (l.partition(':') for l in m.group(1).splitlines() if ':' in l))


def md_files():
    for r, ds, fs in os.walk(ROOT):
        ds[:] = [d for d in ds if d not in ('.git', 'node_modules')]
        for f in fs:
            if f.endswith('.md'): yield os.path.join(r, f)


# skills and agents
skills = sorted(os.listdir(os.path.join(PLUGIN, 'skills')))
words = 0
for s in skills:
    p = os.path.join(PLUGIN, 'skills', s, 'SKILL.md')
    f = front(read(p))
    check(f.get('name') == s and f.get('description'), f'skill {s}: name matches its folder, has a description')
    words += len(f.get('description', '').split())
check(words <= 160, f'the skill descriptions every session lists stay short ({words} words)')
check(len(read(os.path.join(PLUGIN, 'skills', 'feature', 'SKILL.md')).split()) <= 1200, 'the feature skill core is at most 1,200 words')
for a in sorted(os.listdir(os.path.join(PLUGIN, 'agents'))):
    f = front(read(os.path.join(PLUGIN, 'agents', a)))
    check(f.get('name') == a[:-3] and f.get('description') and f.get('tools'), f'agent {a[:-3]}: name matches its file, has a description and tools')
    check('Skill' in f.get('tools', ''), f'agent {a[:-3]} can load the skills the config gives it')
reviewer = read(os.path.join(PLUGIN, 'agents', 'reviewer.md'))
check('Edit' in front(reviewer)['tools'] and 'Write' not in front(reviewer)['tools'], 'the reviewer edits only its spec (no Write tool)')
check("You read, you don't run" in reviewer, 'the reviewer runs no tests')

# links
for p in md_files():
    for link in re.findall(r'\]\(([^)#\s]+)(?:#[^)]*)?\)', read(p)):
        if re.match(r'[a-z]+:', link): continue
        check(os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), link))), f'{os.path.relpath(p, ROOT)} links to {link}, which exists')

# config keys the skills name exist in the reference
ref = read(os.path.join(PLUGIN, 'skills', 'setup', 'references', 'config.yml'))
keys = set(re.findall(r'^\s*-?\s*([a-z_]+):', ref, re.M)) | set(re.findall(r'[{,]\s*([a-z_]+):', ref))
texts = ''.join(read(p) for p in md_files() if p.startswith(PLUGIN))
for k in sorted(set(re.findall(r'`(?:flow|steps|defaults)\.([a-z_]+)`', texts))):
    check(k in keys, f'config key {k} named in the skills is in the reference')
for ex in sorted(os.listdir(os.path.join(ROOT, 'examples'))):
    for k in set(re.findall(r'^\s*-?\s*([a-z_]+):', read(os.path.join(ROOT, 'examples', ex)), re.M)) | set(re.findall(r'[{,]\s*([a-z_]+):', read(os.path.join(ROOT, 'examples', ex)))):
        check(k in keys, f'example {ex}: key {k} is in the reference')

# one name per step: the config's steps are the lessons headings the agents and the retro read
steps = re.findall(r'^  ([a-z]+):\s+\{', ref, re.M)
check(steps == ['brainstorm', 'interview', 'research', 'plan', 'build', 'review', 'investigate', 'retro'], 'the config lists the eight steps', steps)
retro = read(os.path.join(PLUGIN, 'skills', 'retro', 'SKILL.md'))
for s, agent in [('plan', 'planner'), ('build', 'builder'), ('review', 'reviewer'), ('investigate', 'investigator')]:
    check(f'`## {s}`' in retro and f'`## {s}`' in read(os.path.join(PLUGIN, 'agents', agent + '.md')),
          f'the {s} step\'s lessons heading is the same in the retro and the {agent} agent')
    check(f'agent: "pereroncito:{agent}"' in ref, f'the {s} step\'s default agent is pereroncito:{agent}, quoted so strict YAML reads it')
check(not re.search(r'\broles?\b', ref + texts), 'no "role" left: the config and the skills say "step"')

# setup: big projects and other plugins
setup = read(os.path.join(PLUGIN, 'skills', 'setup', 'SKILL.md'))
check('final_checks' in setup and '`check`' in setup and 'Never install anything yourself' in setup,
      'setup measures checks (final_checks for slow ones), has a check mode, and installs nothing itself')
check('final_checks' in read(os.path.join(PLUGIN, 'agents', 'builder.md')) or 'final_check' in read(os.path.join(PLUGIN, 'agents', 'builder.md')),
      'the builder runs the final checks at the evidence step')
plugins = read(os.path.join(PLUGIN, 'skills', 'setup', 'references', 'plugins.md'))
check('superpowers@claude-plugins-official' in plugins and 'Discover' in plugins, 'setup knows how to install the plugins it suggests')
# examples name no one's plugin: a skill from another plugin is a placeholder
named = re.compile(r'\b(superpowers|mattpocock[-a-z]*):')
for ex in sorted(os.listdir(os.path.join(ROOT, 'examples'))):
    check(not named.search(read(os.path.join(ROOT, 'examples', ex))), f'example {ex} uses placeholders for other plugins\' skills')
check(not named.search(ref), 'the config reference uses placeholders for other plugins\' skills')
readme_cfg = read(os.path.join(ROOT, 'README.md'))
check(not named.search(readme_cfg), 'the README\'s config and names use placeholders for other plugins\' skills')

# the directory's policy: nothing here sends the user to a plugin source outside the directory
for p in md_files():
    t = read(p)
    check('marketplace add' not in t.replace('marketplace add Pereroncito/engineering-claude-plugin-lite', ''),
          f'{os.path.relpath(p, ROOT)} adds no other marketplace')
check(not re.search(r'\b(npx|uvx|pipx run|bunx)\b', ref), 'the config reference runs no package fetched on the fly')
for ex in sorted(os.listdir(os.path.join(ROOT, 'examples'))):
    check('marketplace add' not in read(os.path.join(ROOT, 'examples', ex)), f'example {ex} adds no other marketplace')

# tiers and gates: which reviews run, and which increments stop for the user
check(re.search(r'^\s*tier: balanced\s+#.*economy.*maximum', ref, re.M) and re.search(r'^\s*gate: every\s+#.*risky.*end', ref, re.M)
      and re.search(r'increment = every.*feature = end', ref), 'the config reference has flow.tier and flow.gate (every | risky | end; increment and feature still read)')
check(re.search(r'#\s*visual: true', ref) and re.search(r'#\s*mutation:', ref), 'a builder can set visual and a mutation command')
check('`flow.tier`' in setup and '`every`' in setup and '`risky`' in setup, 'setup asks the tier and the gates')

# statuses: the template's list is the execute table's
tpl = read(os.path.join(PLUGIN, 'skills', 'feature', 'references', 'spec-template.md'))
statuses = re.search(r'status: planning\s+# (.*)', tpl).group(1).split(' | ')
table = read(os.path.join(PLUGIN, 'skills', 'feature', 'references', 'execute.md'))
for s in statuses:
    check(f'`{s}`' in table, f'status {s} has a row in the execute table')

# what keeps a feature cheap: short plans, light rounds, the round's builder continued, a fresh session when long
planner = read(os.path.join(PLUGIN, 'agents', 'planner.md'))
builder = read(os.path.join(PLUGIN, 'agents', 'builder.md'))
check('under about 1,500 words' in planner and "**Name the code, don't write it.**" in planner and 'under about 1,500 words' in tpl,
      'the planner names the code instead of writing it, in under about 1,500 words')
check('**A light round**' in table and '(light)' in table and '## Light mode' in builder and 'set `status: reviewing` instead' in builder,
      'a rename or rewording at a gate is a light round, without a cold review unless it needs more')
check('**One round per batch.**' in table and '**Continue the round\'s builder**' in table and '**Continued** (SendMessage)' in builder,
      'requests join the running round; fix, evidence and rounds continue the round\'s builder')
check('**Keep the session light.**' in table and 'resume <slug>' in table, 'at a gate the flow suggests resume in a new session once the context has grown')

# test-first: one behaviour at a time, red on the assertion, and a red check the reviewer can read
check('**One behaviour at a time, red first.**' in builder and 'must fail on\n   its assertion' in builder and 'tidy what you wrote' in builder,
      'the builder works one behaviour at a time, red on its assertion, then tidies with the tests green')
check('3. **Red check.**' in builder and 'read-tree -u --reset <base>' in builder and 'find "$w" -type l -delete' in builder
      and 'Red check: none, <why>' in builder and "fix's base" in builder,
      'the builder runs the new tests at the round\'s base (a throwaway worktree, links removed first); a fix gets its own base')
check('no `Red check:` for the round' in reviewer and 'passed at the base' in reviewer and '`Red check:`' in tpl,
      'the reviewer blocks a missing or failed red check, and the spec template asks for it')

# tiers and gates: the risk mark, the gates question, economy one at a time
planfile = read(os.path.join(PLUGIN, 'skills', 'feature', 'references', 'plan.md'))
feat_tpl = read(os.path.join(PLUGIN, 'skills', 'feature', 'references', 'feature-template.md'))
check('`Risk: high - <reasons>` or `Risk: low`' in planner and 'Risk: high - <reasons> | Risk: low' in tpl,
      'the planner ends the plan with the Risk line, as the template shows')
check(re.search(r'^risk:', tpl, re.M) and re.search(r'^risk_why:', tpl, re.M) and re.search(r'^passes:', tpl, re.M),
      'the spec template has risk, risk_why and passes')
check(re.search(r'^gates:', feat_tpl, re.M), 'the feature file carries its gates')
check('`economy`' in planfile and 'one at a time' in planfile and 'I3 is risky' in planfile and '`gates`' in planfile
      and 'light round always stops' in planfile, 'plan.md: economy runs research and plans one at a time, P2 shows the risk, Start asks the gates')

# the extra reviews: security and architecture passes on high risk, the risk raised as a finding
for f, words in (('security.md', ('Blocks:', 'authoris', 'injection', 'idempot', 'secret', 'personal data')),
                 ('architecture.md', ('Blocks:', 'boundar', 'contract', 'migration', 'shared'))):
    p = os.path.join(PLUGIN, 'skills', 'feature', 'references', f)
    t = read(p) if os.path.exists(p) else ''
    check(all(w.lower() in t.lower() for w in words) and t.count('Blocks:') >= 4, f'{f}: the checklist, each item saying what blocks')
check('## Security mode' in reviewer and '## Architecture mode' in reviewer and '../skills/feature/references/security.md' in reviewer
      and '../skills/feature/references/architecture.md' in reviewer, 'the reviewer has Security and Architecture modes, each reading its checklist')
check('`passes:`' in reviewer and 'Passes due' in reviewer and 'Risk should be high' in reviewer and 'Security pass <k>' in reviewer,
      'the reviewer records its pass, sets evidence only after the last pass due, and raises the risk as a finding')

# the loop: the next review due, the gate decision per feature, the regression run on maximum
skill = read(os.path.join(PLUGIN, 'skills', 'feature', 'SKILL.md'))
check('**Required reviews.**' in table and 'Security mode' in table and 'Architecture mode' in table and '`passes`' in table
      and 'Risk should be high' in table, 'execute.md: the reviewing row applies a raised risk and launches the next review due')
check('+1 on `maximum`' in table and 'empty `passes`' in table, 'execute.md: maximum allows one more round; a fix or a change round empties the passes')
check('`auto:' in table and '`risky`' in table and '`end`' in table and 'visual: true' in table and 'light round always stops' in table,
      'execute.md: the gate decision per gates, logged as auto, light rounds always stop')
check('**Regression run**' in table and "first increment's `base`" in table and 'never in parallel' in table,
      "execute.md: maximum's regression run before the close; economy never builds in parallel")
check('Approve <feature>?' in table, 'the close asks for approval when an increment passed without a gate')
check('`gates`' in skill and 'Passes due' in skill and '`economy`' in skill,
      "the feature skill: gates skip only where the feature's gates say, the prompt names the passes due, economy runs one agent at a time")

# final review: a pass is cleared only by a code change, the reviewer decides by membership, a change round always stops
fix_mode = builder.split('## Fix mode')[1].split('## ')[0]
check('empty `passes:`' in fix_mode and 'empty `passes:`' not in reviewer and 'every name in `Passes due` is in `passes:`' in reviewer
      and 'None due' in table, 'only a code change clears the passes; the reviewer sets evidence when every pass due is in passes')
check('`round:` above 1' in table, 'a change round, asked at a gate, at the close or by the regression run, always stops')
check('Security pass or an Architecture pass' in fix_mode and 'Security pass or an Architecture pass' in table,
      'Fix mode fixes the newest round of whichever review blocked')
check('`# Review`, its `passes:`' in reviewer, "the reviewer's own limits name the passes it writes")
check('from now on' in table, 'the user can change the feature\'s gates at any gate')

# mutation on maximum, the retro's counts, the release
check('`mutation`' in builder and '`maximum`' in builder and 'not a block' in builder and 'git status' in builder,
      "the builder runs its mutation command at the evidence step on maximum and high risk, and leaves the files as they were")
check('`auto:`' in retro and 'passes' in retro.lower() and 'Security pass' in retro, 'the retro counts gates asked against auto-passed, and the extra passes')
readme = read(os.path.join(ROOT, 'README.md'))
check('## Tiers and gates' in readme and '`economy`' in readme and '`risky`' in readme, 'the README explains the tiers and the gates')
version = re.search(r'"version": "([0-9.]+)"', read(os.path.join(PLUGIN, '.claude-plugin', 'plugin.json'))).group(1)
check(version == '0.4.0' and read(os.path.join(ROOT, 'CHANGELOG.md')).split('\n## ')[1].startswith(version),
      'version 0.4.0, the newest changelog entry', version)

# nothing private: this is the open version of a private flow
private = re.compile(r'kely|kweb|kgame|kunity|kart\b|carriercheck', re.I)
for p in list(md_files()) + [os.path.join(r, f) for r, _, fs in os.walk(ROOT) if '.git' not in r for f in fs if f.endswith(('.json', '.yml', '.py'))]:
    if p == os.path.abspath(__file__): continue
    m = private.search(read(p))
    check(not m, f'{os.path.relpath(p, ROOT)} names nothing private', m and m.group(0))

print('\n' + ('all passed' if not fails else f'{len(fails)} failed'))
sys.exit(1 if fails else 0)
