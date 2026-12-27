# aurora-cloudbank-symbolic#1622 (PR): docs: reconcile migrated Aurora plug-in constellation

- URL: <https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1622>
- State at archive: open (closing as superseded by #1776)
- Author: AUo959
- Created: 2026-10-01T01:30:10Z
- Updated: 2026-12-13T02:49:30Z
- Labels: ci: pending
- Head: `codex/plugin-constellation-consolidation-20260930` @ `98c9b7a9a4d1417ae50dc24b800f79467939e2aa` (also preserved at refs/pull/1622/head)
- Base: `main`

## Disposition

Superseded by aurora-cloudbank-symbolic#1776 (merged 2026-12-13, squash 4682bbd), the deliberate trimmed recovery of this PR's plug-in handoff map. The two conflicted. #1776 omits the provenance inventory and private instruction text this PR carried. Owner approved (Travis, 2026-12-13 "proceed" on the recommendation to land #1776 and archive-close #1622).

## Files changed

- AGENTS.md (+9/-0)
- docs/plugins/README.md (+157/-0)
- docs/plugins/RESPONSIBILITY_MAP.md (+44/-0)
- docs/plugins/provenance.json (+601/-0)

## Original body

````text
Migrated RiverThread instructions identify the interface as both Archy and RiverThread, while legacy Aurora configuration presents historical symbolic seals and deployment claims as current. This change adds repository-scoped identity guidance that preserves the historical linkage, separates canon history, implementation evidence and simulation state, and defines inputs, outputs and authority boundaries for all nine interfaces.

The four-file change includes a hashed provenance inventory (104 reference files, 64 distinct byte hashes), a responsibility map and an AGENTS.md entry point. Installed plug-in caches, runtime code, CanonRec and simulation state remain unchanged; this is not a plug-in release or canon promotion.

Validation: 10 existing canon-provenance/consistency tests passed; instruction/manifest/reference and repository-source hashes, document links and relay identity separation checked; git diff --check passed. Current evidence is pinned to CloudBank 0fac980967ac7802a399f091fadf24bcd67b3126. Full application tests were not run for this documentation-only change.
````

## Comments (9)

### vercel[bot] at 2026-10-01T01:30:16Z

````text
[vc]: #FcPIpV1hfBZWMtAMIPgRJzUQl2IMcuqPQyV8PP9Lizc=:eyJpc01vbm9yZXBvIjp0cnVlLCJ0eXBlIjoiZ2l0aHViIiwicHJvamVjdHMiOlt7Im5hbWUiOiJhdXJvcmEtY2xvdWRiYW5rLXN5bWJvbGljIiwicHJvamVjdElkIjoicHJqX01zRWhFd3UyQ3hSZ0I1TjFkbDc1TXBpYUowVTkiLCJsaXZlRmVlZGJhY2siOnsicmVzb2x2ZWQiOjAsInVucmVzb2x2ZWQiOjAsInRvdGFsIjowLCJsaW5rIjoiYXVyb3JhLWNsb3VkYmFuay1zeW1ib2xpYy1naXQtY29kZXgtcGx1LTI4Y2EzNS1hdW85NTlzLXByb2plY3RzLnZlcmNlbC5hcHAifSwiaW5zcGVjdG9yVXJsIjoiaHR0cHM6Ly92ZXJjZWwuY29tL2F1bzk1OXMtcHJvamVjdHMvYXVyb3JhLWNsb3VkYmFuay1zeW1ib2xpYy81Q1R0NFNEQUtqVEx6VmtKcVlEc3VkeXJOSFU3IiwicHJldmlld1VybCI6ImF1cm9yYS1jbG91ZGJhbmstc3ltYm9saWMtZ2l0LWNvZGV4LXBsdS0yOGNhMzUtYXVvOTU5cy1wcm9qZWN0cy52ZXJjZWwuYXBwIiwibmV4dENvbW1pdFN0YXR1cyI6IkRFUExPWUVEIiwicm9vdERpcmVjdG9yeSI6bnVsbH1dfQ==
The latest updates on your projects. Learn more about [Vercel for GitHub](https://vercel.link/github-learn-more).

| Project | Deployment | Actions | Updated |
| :--- | :----- | :------ | :------ |
| <a href="https://vercel.com/auo959s-projects/aurora-cloudbank-symbolic"><sup><img src="https://vercel.com/api/www/avatar?projectId=prj_MsEhEwu2CxRgB5N1dl75MpiaJ0U9&teamId=team_4v0MbCDa7r9lAeAfd11Ujbl4&s=32" width="16" height="16" align="middle" alt="" /></sup></a> [aurora-cloudbank-symbolic](https://vercel.com/auo959s-projects/aurora-cloudbank-symbolic) | ![Ready](https://vercel.com/static/status/ready.svg) [Ready](https://vercel.com/auo959s-projects/aurora-cloudbank-symbolic/5CTt4SDAKjTLzVkJqYDsudyrNHU7) | [Preview](https://aurora-cloudbank-symbolic-git-codex-plu-28ca35-auo959s-projects.vercel.app) | <relative-time datetime="2026-12-13T02:38:43.366Z">Dec 13, 2026 2:38am UTC</relative-time> |
````

### github-actions[bot] at 2026-10-01T01:30:22Z

````text
<!-- project-board-ci-sync:status -->
✅ **CI Status Update**

Latest run: CI checks have passed (conclusion: `success`).

Intended project board status: **In Review**.
````

### codacy-production[bot] at 2026-10-01T01:31:08Z

````text
## Up to standards :white_check_mark:
<details><summary><strong>🟢 Issues</strong>  <code>0 issues</code></summary>

> <br/>
>
> 
>
> **Results:**
> `0` new issues
>
>
>
> [View in Codacy](https://app.codacy.com/gh/AUo959/aurora-cloudbank-symbolic/pull-requests/1622/issues)
> <br/>
</details>







<sub>`NEW` Get contextual insights on your PRs based on Codacy's metrics, along with PR and Jira context, without leaving GitHub. [Enable AI reviewer](https://app.codacy.com/organizations/gh/AUo959/integrations/provider)</sub>
<sub>`TIP` This summary will be updated as you push new changes.</sub>

<!-- a1b2c3d4-e5f6-7890-abcd-ef1234567890 -->
````

### sonarqubecloud[bot] at 2026-10-01T01:32:23Z

````text
## [![Quality Gate Passed](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/checks/QualityGateBadge/qg-passed-20px.png 'Quality Gate Passed')](https://sonarcloud.io/dashboard?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622) **Quality Gate passed**  
Issues  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0 New issues](https://sonarcloud.io/project/issues?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&issueStatuses=OPEN,CONFIRMED&sinceLeakPeriod=true)  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/accepted-16px.png '') [0 Accepted issues](https://sonarcloud.io/project/issues?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&issueStatuses=ACCEPTED)

Measures  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0 Security Hotspots](https://sonarcloud.io/project/security_hotspots?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&issueStatuses=OPEN,CONFIRMED&sinceLeakPeriod=true)  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0.0% Coverage on New Code](https://sonarcloud.io/component_measures?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&metric=new_coverage&view=list)  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0.0% Duplication on New Code](https://sonarcloud.io/component_measures?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&metric=new_duplicated_lines_density&view=list)  
  
<!-- sqra-placement-anchor -->
[See analysis details on SonarQube Cloud](https://sonarcloud.io/dashboard?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622)
````

### github-actions[bot] at 2026-10-31T09:07:39Z

````text
This pull request has been automatically marked as stale because it has not had activity for 30 days. It will be archived if no further activity occurs.
````

### github-actions[bot] at 2026-11-08T09:07:24Z

````text
This pull request has been automatically archived due to inactivity.
````

### AUo959 at 2026-12-12T02:51:00Z

````text
Reopened: the stale bot closed this on inactivity with no delivery check and no backlog archive. That bot no longer closes items (#1785). This item is in the lost-intent inventory and implementation plan at `AUo959/Aurora_ORIONCORE_Directory_Main` `reports/analysis/lost_intent_full_inventory__2026-12-12.md`, which records its successor status and planned phase.


---
_Generated by [Claude Code](https://claude.ai/code)_
````

### github-actions[bot] at 2026-12-12T02:51:35Z

````text
<!-- PR_EVALUATION -->
✅ **PR Evaluation: PASSED** (Score: 0.97/1.00)
````

### sonarqubecloud[bot] at 2026-12-13T02:39:00Z

````text
## [![Quality Gate Passed](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/checks/QualityGateBadge/qg-passed-20px.png 'Quality Gate Passed')](https://sonarcloud.io/dashboard?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622) **Quality Gate passed**  
Issues  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0 New issues](https://sonarcloud.io/project/issues?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&issueStatuses=OPEN,CONFIRMED&sinceLeakPeriod=true)  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/accepted-16px.png '') [0 Accepted issues](https://sonarcloud.io/project/issues?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&issueStatuses=ACCEPTED)

Measures  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0 Security Hotspots](https://sonarcloud.io/project/security_hotspots?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&issueStatuses=OPEN,CONFIRMED&sinceLeakPeriod=true)  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0.0% Coverage on New Code](https://sonarcloud.io/component_measures?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&metric=new_coverage&view=list)  
![](https://sonarsource.github.io/sonarcloud-github-static-resources/v2/common/passed-16px.png '') [0.0% Duplication on New Code](https://sonarcloud.io/component_measures?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622&metric=new_duplicated_lines_density&view=list)  
  
<!-- sqra-placement-anchor -->
[See analysis details on SonarQube Cloud](https://sonarcloud.io/dashboard?id=AUo959_aurora-cloudbank-symbolic&pullRequest=1622)
````
