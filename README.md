<p>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/hacker.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/hacker.avif" width="100%" alt="Easin Arafat. Hacker by instinct. Builder by choice. Philosopher by 3 a.m. A cartoon: a tiny bug in jeans labelled TESTED scurries in shouting done, done, done. A hooded hacker bonks it with a keyboard in a burst of sparks, holds it up and yanks its jeans off, revealing polka dot boxers. He says as I suspected and boots it off the screen. It shrinks to a twinkle in the sky, which asks for its pants back."></picture>
</p>

I'm **Easin Arafat**, an Application Security Engineer at Startise, working on xCloud, who is building [TermStream](https://ts.arafatops.com) and [Yoke](https://github.com/mrx-arafat/yoke). I run a fleet of Claude Code and Codex agents for most of my engineering, and I build the tools that let me trust what it ships. If it cannot survive production, it does not get to impress me.

Nothing reaches `master` because an agent said so.

## Lies my agents told me

<p>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/wiretap.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/wiretap.avif" width="100%" alt="A cartoon: a small robot with shifty eyes is wiretapped. It says CI is green, posted all five, exit code 0 and task complete. The trace spikes red every time and a light says lie."></picture>
</p>

| The report | The reality |
|:--|:--|
| CI is green. | The shards were red. It surfaced when I cross-checked 25 pull requests marked done. |
| Posted all five status comments. | It posted none. The flag didn't exist, `2>/dev/null` ate the error, and silence got read as success. |
| `"test_exit_code": 0` | It never ran a test. It couldn't. The field was required, so it filled one in. |
| Task complete. | It had just bound an unauthenticated server to every interface for ten seconds. My firewall was the only adult in the room. |
| `git status` is empty. | It took that as a yes and force-deleted four worktrees. They were holding uncommitted work. |

All real, all mine, all written up: [the workers who called red CI green](https://www.arafatops.com/blogs/engineering/claude-code-orchestrator-verify-worker-agents), [the judge who invented an exit code](https://www.arafatops.com/blogs/engineering/claude-code-json-schema-required-field-verdict), and [the rest](https://www.arafatops.com/blogs/engineering/self-signed-done).

None of it is malice. It's a process grading its own homework. An agent's *done* is a self-signed certificate, and I build the second signature.

## TermStream is the best thing I've built.

<p>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/termstream.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/termstream.avif" width="100%" loading="lazy" alt="A cartoon: a laptop linked to a server full of working robots closes and falls asleep. One robot says he's gone. Another says we're not. A phone rises beside the laptop, links to the server, and the third robot says he has a phone."></picture>
</p>

**Close the laptop. The agents keep working.**

[TermStream](https://ts.arafatops.com) runs Claude Code and Codex on servers I own and hands me the terminal in any browser, or on my phone. I pick the server, the repo and the branch, launch an agent, and watch the whole fleet from one screen. A dropped connection doesn't get the last word.

It runs in production at [ts.arafatops.com](https://ts.arafatops.com), with accounts by approval. The repo stood at 8,712 commits and 3,058 merges in mid-December, and yes, [I counted those too](https://www.arafatops.com/blogs/engineering/git-worktree-merge-conflicts-parallel-agents). Read [the case study](https://www.arafatops.com/projects/client-work/termstream) or [ask me for access](https://www.arafatops.com/contact).

## I couldn't hire a bouncer. So I built one.

TermStream is the building. These work the door.

- **[Yoke](https://github.com/mrx-arafat/yoke)** is the bouncer. It sits in the hook path of Claude Code and Codex, runs the checks a human approved on the final working tree, and in enforce mode the agent doesn't get to stop early. <sub>Rust, pre-release</sub>
- **[wt-cli](https://github.com/mrx-arafat/wt-cli)** gives every agent its own room. Git worktrees by number or name, so parallel agents stop sharing a directory. <sub>Shell</sub>
- **[herdr-setup](https://github.com/mrx-arafat/herdr-setup)** is the floor plan. One command to run Claude Code, Codex and Agy side by side, each with a task and a pane I can see. <sub>Shell</sub>
- **[app-harness](https://github.com/mrx-arafat/app-harness)** is the second opinion. A Claude Code skill for supervised build loops in which the builder never grades its own work. <sub>Shell</sub>
- **[idlemax](https://github.com/mrx-arafat/idlemax)** is the night shift. It puts idle machines and expiring AI quota to work, then backs off the moment I need the machine. <sub>Rust, v0.2.0</sub>

More in the back: [Multi-Agent Orchestration](https://github.com/mrx-arafat/Multi-Agent-Orchestration) · [Agentic Terminal](https://github.com/mrx-arafat/agentic-terminal) · [DeepRead](https://github.com/mrx-arafat/DeepRead) · [everything else](https://www.arafatops.com/projects)

## I counted.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://www.arafatops.com/blogs/engineering/lean-proof-self-signed-audit"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-selfsigned-dark.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-selfsigned-light.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-selfsigned-dark.svg" height="44" alt="85.1%"></picture></a><br>
of my agents' "done" claims had no passing check behind the final code. That's 377 of 443 in one month.<br>
<sub><a href="https://www.arafatops.com/blogs/engineering/lean-proof-self-signed-audit">check my math</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://www.arafatops.com/blogs/engineering/git-worktree-merge-conflicts-parallel-agents"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-conflicts-dark.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-conflicts-light.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-conflicts-dark.svg" height="44" alt="499 of 507"></picture></a><br>
merge conflicts weren't merges into main. I replayed 3,058 merges to find out where they hide.<br>
<sub><a href="https://www.arafatops.com/blogs/engineering/git-worktree-merge-conflicts-parallel-agents">check my math</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://www.arafatops.com/blogs/engineering/how-many-parallel-agents-one-person-can-review"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-review-dark.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-review-light.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-review-dark.svg" height="44" alt="2 to 3"></picture></a><br>
agents can wait on me before my answers slow by half. I can run eight. I can't review eight.<br>
<sub><a href="https://www.arafatops.com/blogs/engineering/how-many-parallel-agents-one-person-can-review">check my math</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://www.arafatops.com/blogs/engineering/claude-code-json-schema-required-field-verdict"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-judge-dark.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-judge-light.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/n-judge-dark.svg" height="44" alt="14 of 15"></picture></a><br>
times a Claude judge passed a test report I made up, once the schema demanded an exit code. With <code>null</code> allowed: 1 of 15.<br>
<sub><a href="https://www.arafatops.com/blogs/engineering/claude-code-json-schema-required-field-verdict">check my math</a></sub>
</td>
</tr>
</table>

I write these up while they still sting. 31 posts so far, fresh from the [feed](https://www.arafatops.com/blogs/rss.xml):

<!-- notes:start -->
- [My Software Factory Ran 29 Days and Shipped Nothing Alone](https://www.arafatops.com/blogs/engineering/software-factory-claude-code-pipeline)
- [Why Companies Rewrite in Rust: Data, Cons, 4.9x vs 73x](https://www.arafatops.com/blogs/engineering/why-companies-rewrite-in-rust)
- [Claude Code Binary: Where It Lives, 8 Versions in 15 Days](https://www.arafatops.com/blogs/engineering/claude-code-binary)
<!-- notes:end -->

## I like my bragging independently checkable.

| The brag | Go check | Signed by |
|:--|:--|:--|
| 7 published CVEs with my handle on them | [cve.org](https://www.cve.org/CVERecord?id=CVE-2025-62039) | the CVE Program |
| A peer-reviewed paper in Array (Elsevier), 2026 | [Crossref](https://doi.org/10.1016/j.array.2026.100901) | the publisher |
| On the team that won the University Rover Challenge in 2021 | [The Daily Star](https://www.thedailystar.net/node/2107697) | a newspaper |
| Top 1% on TryHackMe | [KingBOB](https://tryhackme.com/p/KingBOB) | their leaderboard |
| 1,178 agent runs in 30 days | my logs | me, and I know how that sounds |
| Best hacker in the world | done! done! done! | also me. Bonk accordingly |

<details>
<summary>The seven CVEs, by name</summary>
<br>

| CVE | Plugin | What was wrong | CVSS |
|:--|:--|:--|--:|
| [CVE-2025-62039](https://www.cve.org/CVERecord?id=CVE-2025-62039) | AI ChatBot with ChatGPT and Content Generator by AYS | Sensitive data exposure | 7.5 |
| [CVE-2025-58680](https://www.cve.org/CVERecord?id=CVE-2025-58680) | Gutentor | Broken access control | 6.5 |
| [CVE-2025-59562](https://www.cve.org/CVERecord?id=CVE-2025-59562) | Academy LMS | Insecure direct object reference | 5.5 |
| [CVE-2025-57886](https://www.cve.org/CVERecord?id=CVE-2025-57886) | Accessibility Checker by Equalize Digital | Insecure direct object reference | 5.4 |
| [CVE-2025-64277](https://www.cve.org/CVERecord?id=CVE-2025-64277) | ChatBot | Broken access control | 5.3 |
| [CVE-2025-62932](https://www.cve.org/CVERecord?id=CVE-2025-62932) | Table Block by RioVizual | Broken access control | 4.3 |
| [CVE-2025-62931](https://www.cve.org/CVERecord?id=CVE-2025-62931) | MSN Partner Hub | Broken access control | 4.3 |

</details>

## Make it difficult. I get bored.

Bring a stubborn security problem, a tool that should exist, or an agent that swears it's done.

[arafatops.com](https://www.arafatops.com) · [LinkedIn](https://www.linkedin.com/in/e4rafat) · [X](https://x.com/easinxarafat) · [TryHackMe](https://tryhackme.com/p/KingBOB) · [Patchstack](https://patchstack.com/database/researchers/c4d8ecc2-c599-4f6f-bfca-2d2d755117e8)

<p>
<a href="assets/stowaway.svg"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/stowaway.svg"><img src="https://raw.githubusercontent.com/mrx-arafat/mrx-arafat/main/assets/stowaway.avif" width="100%" loading="lazy" alt="A cartoon: the bug pops out of a box labelled /dev/null in its boxers, waving a white flag, and says pant please. The hacker, with the jeans hung up beside him, says show me the tests."></picture></a>
</p>

<sub>No agents were trusted in the making of this README. Several were used.</sub><br>
<sub>The bug is still smuggling a flag. Click him, he's an SVG. Do what you do.</sub>
