# How a task runs

The template of a run, drawn from `project-workflow` and `new-app`. Where the text of an instruction differs, the text wins.

The coordinator is the chat that takes requests and talks to the user, a worker is a thread, a subagent does one subtask. Without a coordinator, one agent does both jobs. Basic rule: the user hardly ever has to talk to a worker, only to the coordinator.

Colours: violet user, blue coordinator, orange worker, teal subagent, yellow decision.

## 1. Request intake

```mermaid
flowchart TD
    req(["User request"]):::user --> type{"Request type? (Coordinator)"}:::dec
    type -->|"New app"| p2new(["Go to 2: plan and design"])
    type -->|"Bugfix, feature"| dup["Worker checks for existing issues"]:::work
    type -->|"Idea only"| idea["Worker creates Idea issue, status Backlog"]:::work
    idea --> ideaOk(["Coordinator confirms capture, no start"]):::coord
    type -->|"Start existing issues"| get["Worker retrieves issues and details"]:::work
    get --> st
    p3(["Go to 3: start question"])
    type -->|"Other"| need{"Worker needed?"}:::dec
    need -->|"No"| direct(["Coordinator answers"]):::coord
    need -->|"Yes"| task["Worker works on task"]:::work
    task --> q{"Question open?"}:::dec
    q -->|"Yes"| ask["Coordinator forwards question, user answers"]:::user
    ask --> task
    q -->|"No"| fin{"Work finished?"}:::dec
    fin -->|"No"| task
    fin -->|"Yes"| res(["Coordinator forwards result"]):::coord
    dup --> match{"Matching issue exists?"}:::dec
    match -->|"No"| p2(["Go to 2: plan and design"])
    match -->|"Yes"| choose{"User: use it, plan anew or stop?"}:::user
    choose -->|"Use it"| st{"Issue status?"}:::dec
    st -->|"Backlog or Todo"| p3
    st -->|"Idea"| p2
    st -->|"In progress or In review"| run(["Coordinator reports state, no second worker"]):::coord
    choose -->|"Plan anew or extend"| p2
    choose -->|"Stop"| stop(["No further action"])
    classDef user fill:#DCCCFF,stroke:#874FFF
    classDef coord fill:#C2E5FF,stroke:#3DADFF
    classDef work fill:#FFE0C2,stroke:#FF9E42
    classDef sub fill:#C6FAF6,stroke:#5AD8CC
    classDef dec fill:#FFECBD,stroke:#FFC943
```

## 2. Plan and design

```mermaid
flowchart TD
    start(["From 1"]) --> info{"All required info available?"}:::dec
    info -->|"No"| wiz["Wizard: user adds missing info"]:::user
    wiz --> info
    wiz -->|"Cancel"| c(["Cancelled, no implementation"])
    info -->|"Yes"| plan["Worker plans next steps"]:::work
    plan --> rp{"User reviews plan (via Coordinator)"}:::user
    rp -->|"Adjust"| plan
    rp -->|"Reject"| x(["Plan rejected, no implementation"])
    rp -->|"Approve"| ui{"New app or new screens?"}:::dec
    ui -->|"No"| iss
    ui -->|"Yes"| des["Design worker creates clickable design"]:::work
    des --> rd{"User reviews design (via Coordinator)"}:::user
    rd -->|"Adjust"| des
    rd -->|"Reject"| y(["Design rejected, no implementation"])
    rd -->|"OK"| newapp{"New app?"}:::dec
    newapp -->|"Yes"| rok{"User OK for new repo?"}:::user
    rok -->|"No"| z(["Stop, no repo"])
    rok -->|"Yes"| repo["Worker sets up repo and GitHub project"]:::work
    newapp -->|"No"| iss["Worker creates or updates issues from template, with the approved design if any and subtasks, status Backlog"]:::work
    repo --> iss
    iss --> p3(["Go to 3: start question"])
    classDef user fill:#DCCCFF,stroke:#874FFF
    classDef coord fill:#C2E5FF,stroke:#3DADFF
    classDef work fill:#FFE0C2,stroke:#FF9E42
    classDef sub fill:#C6FAF6,stroke:#5AD8CC
    classDef dec fill:#FFECBD,stroke:#FFC943
```

## 3. Start

```mermaid
flowchart TD
    start(["From 1 or 2"]) --> chk["Coordinator checks issues: fields, dependencies, overlaps"]:::coord
    chk --> full{"All fields set?"}:::dec
    full -->|"No"| fix["Worker completes the issue"]:::work
    fix --> chk
    full -->|"Yes"| ok{"User: start now?"}:::user
    ok -->|"No"| x(["Stays in Backlog"])
    ok -->|"Yes"| block{"Set status Todo. Blocked by an open issue?"}:::dec
    block -->|"Yes"| wait["Status Backlog, wait until the blocker is merged"]:::coord
    wait --> gone{"Blocker cancelled?"}:::dec
    gone -->|"No"| block
    gone -->|"Yes"| chk
    block -->|"No"| one["One worker per issue, status In progress"]:::work
    one --> br{"Issue branch exists?"}:::dec
    br -->|"No"| mk["Create issue branch"]:::work
    mk --> sw["Switch to issue branch"]:::work
    br -->|"Yes"| sw
    sw --> p4(["Go to 4: build"])
    classDef user fill:#DCCCFF,stroke:#874FFF
    classDef coord fill:#C2E5FF,stroke:#3DADFF
    classDef work fill:#FFE0C2,stroke:#FF9E42
    classDef sub fill:#C6FAF6,stroke:#5AD8CC
    classDef dec fill:#FFECBD,stroke:#FFC943
```

## 4. Build and review

```mermaid
flowchart TD
    start(["From 3 or 5"]) --> has{"Issue has subtasks?"}:::dec
    has -->|"No"| direct["Worker works on the issue"]:::work
    direct --> q1{"Anything unclear?"}:::dec
    q1 -->|"Yes"| ask1["Coordinator forwards question, user answers"]:::user
    ask1 --> direct
    q1 -->|"No"| fin1{"Work finished?"}:::dec
    fin1 -->|"No"| direct
    has -->|"Yes"| del["Worker delegates subtasks"]:::work
    del --> sw["Subagent works on subtask on the issue branch, status In progress"]:::sub
    sw --> q2{"Anything unclear?"}:::dec
    q2 -->|"Yes"| w{"Worker can answer?"}:::dec
    w -->|"Yes"| sw
    w -->|"No"| ask2["Worker and Coordinator forward question, user answers"]:::user
    ask2 --> sw
    q2 -->|"No"| fin2{"Subtask finished?"}:::dec
    fin2 -->|"No"| sw
    fin2 -->|"Yes"| sdone["Subtask status Done"]:::work
    fin1 -->|"Yes"| rev{"Reviewer: Done when met?"}:::dec
    sdone --> rev
    rev -->|"No"| twice{"Failed twice?"}:::dec
    twice -->|"No"| has
    twice -->|"Yes"| help{"User: retry or stop? (via Coordinator)"}:::user
    help -->|"Retry with new input"| has
    help -->|"Stop"| halt(["Handoff written, issue back to Todo"])
    rev -->|"Yes"| p5(["Go to 5: pull request"])
    classDef user fill:#DCCCFF,stroke:#874FFF
    classDef work fill:#FFE0C2,stroke:#FF9E42
    classDef sub fill:#C6FAF6,stroke:#5AD8CC
    classDef dec fill:#FFECBD,stroke:#FFC943
```

## 5. Pull request and merge

```mermaid
flowchart TD
    start(["From 4"]) --> pr["Create or update the issue pull request, status In review"]:::work
    pr --> ci{"CI green?"}:::dec
    ci -->|"No"| p4(["Back to 4: fix, status In progress"])
    ci -->|"Yes"| rep["Coordinator reports CI result"]:::coord
    rep --> perm{"Standing merge permission active?"}:::dec
    perm -->|"Yes"| merge["Worker squash-merges"]:::work
    merge --> okm{"Merge succeeded?"}:::dec
    okm -->|"No: conflict or blocked"| upd["Worker merges main into branch or reports the block"]:::work
    upd --> ci
    perm -->|"No"| appr{"User approves merge? (via Coordinator)"}:::user
    appr -->|"Yes"| merge
    appr -->|"Changes wanted"| p4
    appr -->|"Not now"| hold["PR stays open, issue In review"]:::coord
    hold -->|"User returns"| appr
    okm -->|"Yes"| done["Issue Done, handoff written, blocked issues released"]:::work
    done --> inf(["Coordinator informs user"]):::coord
    classDef user fill:#DCCCFF,stroke:#874FFF
    classDef coord fill:#C2E5FF,stroke:#3DADFF
    classDef work fill:#FFE0C2,stroke:#FF9E42
    classDef sub fill:#C6FAF6,stroke:#5AD8CC
    classDef dec fill:#FFECBD,stroke:#FFC943
```
