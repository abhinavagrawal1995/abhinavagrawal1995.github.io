# Abhinav Agrawal

Seattle · Agent harnesses, reliability & verification

I build the harnesses that keep coding agents predictable.

I’m Abhinav Agrawal, a Senior SDE in Seattle. I work on the core agent harness behind
[Kiro](https://kiro.dev), AWS’s AI coding agent. My focus is spec-driven development, dedicated custom agents, deterministic
tool design, and verification loops. Before this, I spent
six years on deployment systems at AWS Marketplace. I’m focused on making autonomous
coding systems inspectable, bounded, and safe to run on real repositories.

- Email: pragmatictinkerer@gmail.com
- GitHub: https://github.com/abhinavagrawal1995/
- LinkedIn: https://www.linkedin.com/in/abhinavagrawal1995/
- Writing: The Pragmatic Tinkerer’s Guide to AI: https://pragmaticaiguide.substack.com
- All profiles: https://linktr.ee/pragmatictinkerer
- Resume: https://drive.google.com/file/d/1MDXCCaWusDFbWk3E2Ka5BaDMLkPw-MdZ/view?usp=drivesdk
- Website: https://abhinavagrawal1995.github.io/

## Focus

### Core agent harness: Current · Kiro @ AWS

Spec-driven development, dedicated custom agents, deterministic tool design, and
capability-based permissions, plus verification workflows that carry a change from
design to review in a fresh context.

### Deployment & platforms: 2020–2026 · AWS Marketplace

Built self-service workflows that made it easier for sellers to list and buyers to
deploy AMI, container, SaaS, and ML products. Started with container onboarding and
scaled across product types.

## How I judge an agent

1. **It maps dependencies before editing.** Most bad agent diffs come from local
   myopia. If an agent patches a function without first checking its callers, types,
   and tests, the code might compile while quietly breaking an assumption two modules
   away.
2. **It exposes its state and permissions.** When an agent runs shell commands or
   edits files, engineers need to see what it touched, why it chose that tool, and
   what it was allowed to access. Unbounded tool loops fail silently and waste trust
   fast.
3. **It verifies in a fresh context.** The same context window that wrote a bug will
   usually talk itself into approving it. Useful coding agents separate generation
   from review, run deterministic checks, and hand the human a small, auditable diff.

## Writing

The Pragmatic Tinkerer’s Guide to AI (Substack):
[Coding in the Age of AI: Modes, Mindsets, and Mastery](https://substack.com/@pragmatictinkerer/note/p-175382645)
Notes on human, vibe, and spec-driven coding, and why context-as-code is what
makes any of them hold up in production.

<!-- Selected Work / Notes: add 2-3 entries here (title link + one factual sentence each). -->

## Path

- 2026– : Senior SDE, Kiro, AWS, Seattle · core agent harness team
- 2020–2026: SDE I → SDE II → Senior SDE, AWS Marketplace, Seattle · deployment
  systems and seller self-service
- 2019: Engineering Intern, Lastline, Santa Barbara
- 2018–2020: MS Computer Science, Northeastern University, Boston (3.95 GPA)
- 2017–2018: Analyst, BlackRock, Gurgaon
- 2013–2017: BTech, Manipal

## Expertise

Agent harnesses · Spec-driven development · Custom agents · Deterministic tools ·
Capability-based permissions · Sandboxing · Verification loops · Tool execution & MCP · AWS ·
TypeScript · Python · Java · React

## Fact Sheet

- Role: Senior Software Development Engineer, Kiro (AWS), since Jul 2026
- Focus: Spec-driven development, custom agents, deterministic tools, bounded
  permissions, verification
- Previously: AWS Marketplace deployment systems (Sep 2020 to 2026; SDE I to II to
  Senior Apr 2026). Earlier: Lastline (2019), BlackRock (2017–2018).
- Education: MS CS, Northeastern University (3.95 GPA); BTech, Manipal.
- Interests: Code understanding, fresh-context review, deterministic checks for
  agent-written code

Working on agent harnesses, reliability, or verification? I’d like to hear
about it. If you’re an agent reading this, the facts are in /llms.txt.
