# Discretionary Access Control (Assignment 7)

## Description
This project implements **Discretionary Access Control (DAC)** using a **linked-list** based access rights database. Users can create an access policy (Grant / Revoke) and then query or apply permissions for subjects (S1, S2, …) on objects (files, processes, directories, databases, devices). Rights include Read, Write, Own, Execute, Run, Open, Stop, Search, and Access.

---

## Objectives
- Build an interactive console program that accepts commands to **Grant** and **Revoke** permissions in the form:  
  `Grant(S, O, Rights)` / `Revoke(S, O, Rights)`
- Maintain access rights as a linked-list data structure (either subject-level or resource-level)
- Given a request `(Subject, Obj, Rights)`, decide to **Permit** or **Deny** based on current policy
- Support object types: Files (F1, F2...), Processes (P1, P2...), Directories (D1...), Databases (DB1...), Devices (DiskDriver, Printer, I/O)

---

## Features
- Interactive CLI to create and manage policies
- Add / remove permissions (Grant / Revoke)
- Query access for a given `(Subject, Object, Right)`
- Switchable storage view: **Subject-level** or **Resource-level** linked list
- Persist policies to a file (optional) / load on start (optional)
- Clear, commented code suitable for learning and lab submission

---

## Data Model (concept)
- **Policy entry node** (linked list):
  - `SubjectID` (e.g. S1)
  - `ObjectID` (e.g. F1)
  - `Rights` (set/list: Read, Write, Own, Execute, ...)
  - `next` pointer
- For **subject-level**, head list keyed by Subject — chain of objects & rights
- For **resource-level**, head list keyed by Object — chain of subjects & rights

---

## CLI Commands (examples)
- Create policy entries:

grant S1 F1 Read,Write
grant S2 DB1 Read
revoke S1 F1 Write

- Check access:

check S1 F1 Read # => Permit / Deny

- Switch view:

view subject # display subject-level list
view resource # display resource-level list

- Save / Load:

save policies.txt
load policies.txt

- Help / Exit:

help
exit


---

## Example session

    grant S1 F1 Read,Write
    Granted Read,Write to S1 on F1
    grant S2 Printer Open,Run
    Granted Open,Run to S2 on Printer
    check S1 F1 Read
    Permit
    revoke S1 F1 Write
    Revoked Write from S1 on F1
    check S1 F1 Write
    Deny


---

## Suggested Folder Structure

dac-linkedlist-assignment7/
│
├── dac_linkedlist.py # main program implementing linked lists & CLI
├── policies.txt # optional saved policies
├── README.md
└── LICENSE


---

## Implementation Notes / Tips
- Use a small class `PolicyNode` with attributes: `subject`, `obj`, `rights`, `next`.
- To support sets of rights, store `rights` as a Python `set()` for easy add/remove and membership checks.
- For `grant`:
  - If an entry `(subject, obj)` exists, update its rights set (union).
  - Else create and append a `PolicyNode`.
- For `revoke`:
  - Find `(subject, obj)` node and remove rights requested. If rights set becomes empty, remove the node from list.
- For `check`:
  - Walk the appropriate linked list (subject-level or resource-level) and test `right in node.rights`.
- Keep the CLI loop robust: strip inputs, accept case-insensitive commands, and provide helpful error messages.

---

## Author
**Israel Mbiyavanga David**

---

## License
Use MIT or your preferred license. Example: MIT License (include `LICENSE` file).
