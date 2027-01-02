# How a task runs

The picture of `project-workflow` and `new-app`. Where they differ from it, they win.

```mermaid
flowchart TD
    request([Request]) --> question{Only a question?}
    question -- yes --> answer([Answer directly])
    question -- no --> newapp{New app or new screens?}
    newapp -- yes --> plan[Plan the app] --> ok1{{Plan approved}}
    ok1 --> design[Clickable design page] --> ok2{{Design approved}}
    ok2 --> issues
    newapp -- no --> issues[Create issues and subtasks]
    issues --> go{{Go from the maintainer}}
    go --> thread[One thread per issue, own branch]
    thread --> agents[Subagents implement]
    agents --> review[Reviewer checks 'Done when']
    review -- not met --> agents
    review -- met --> pr[Small pull request]
    pr --> ci{CI green?}
    ci -- no --> agents
    ci -- yes --> ok3{{Merge approved}}
    ok3 --> merge[Squash merge] --> done([Issue done, handoff written])
```

Six-sided boxes wait for the maintainer. Merging needs no approval while `autoMerge` is on or a stated period without approval is running.
