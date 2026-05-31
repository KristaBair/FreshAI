---
name: Deployment secrets vs dev secrets
description: Why a deployed Replit app can 401/crash-loop even when dev works
---

# Deployment secrets are separate from dev secrets

A secret present in the development environment is NOT automatically available in
the published (production) deployment. It must be added to the deployment's secret
store as well.

**Why:** A deployed app kept crash-looping with an OpenAI 401 because the required
API key secret existed in dev but had never been added to the prod deployment env.

**How to apply:** When a deployed app fails auth/config but dev works fine, suspect
a missing secret in the deployment environment first — check that every secret the
code reads exists in prod, not just dev.
