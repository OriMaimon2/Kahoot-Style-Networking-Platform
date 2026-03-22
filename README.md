# Kahoot-Style Networking Platform

A real-time, multiplayer quiz game inspired by Kahoot, implemented in Python as a client-server networking project.

This repository contains a complete local quiz platform with:
- A multithreaded TCP server
- A GUI desktop client (CustomTkinter)
- SQLite-backed question and user storage
- Encrypted text messages and serialized object transfer for quiz data

## Project Goals

This project demonstrates practical use of:
- Socket programming (`TCP`, client-server communication)
- Concurrency with threads (multiple connected clients)
- Application-layer protocol design (flags, handshakes, message ordering)
- GUI design for interactive multiplayer gameplay
- Local persistence via SQLite databases

## Main Capabilities

- User registration and sign-in flow
- Category selection (`Wars`, `Math`, `Countries`)
- Two roles:
  - `Admin`: creates and controls a quiz session
  - `Player`: joins a quiz using a 6-digit code
- Timed questions (30-second countdown)
- Live scoreboard updates between questions
- Winner announcement at the end
- Broadcast of question and ranking data to all participants

## Repository Structure

```
Kahoot-Style-Networking-Platform/
|-- Client.py
|-- Server.py
|-- classes_project.py
|-- images/
|   |-- Kahoot_Logo.png
|   |-- orange_block.jpg
|   |-- red_block.jpg
|   |-- green_block.jpg
|   |-- blue_block.jpg
|   |-- (additional png variants)
|-- final project PDF (Hebrew)
```

## Architecture Overview

### 1) `Server.py`

Responsibilities:
- Starts a TCP server on `127.0.0.1:5001`
- Accepts incoming client connections
- Creates one thread per connected client (`handle_client1`)
- Initializes and seeds quiz questions into `Kahoot.db`
- Manages user auth records in `userdata.db`
- Creates and tracks active quiz sessions in memory (`quizes` list)
- Handles role-specific game flow:
  - Admin: create session, broadcast questions, broadcast scoreboard
  - Player: join by code, send score updates

### 2) `Client.py`

Responsibilities:
- Connects to server socket
- Provides full game GUI with `customtkinter`
- Handles:
  - Sign in / register screens
  - Category and role selection
  - Admin waiting room and quiz control
  - Player join by code and answer input
  - Timed rounds and scoring table display

### 3) `classes_project.py`

Shared domain logic and helpers:
- Classes:
  - `question`
  - `categorie`
  - `quiz`
  - `user`
- Serialization helpers:
  - `sendAnItem(...)`
  - `recvAnItem(...)`
- AES-CBC helpers:
  - `encrypt(...)`
  - `decrypt(...)`
- UI helper:
  - `MyCheckboxFrame`

## Networking and Protocol

The application uses a hybrid protocol over TCP:

- **Encrypted fixed-size/control messages** using `cp.encrypt(...)` and `cp.decrypt(...)`
- **Length-prefixed serialized objects** (pickle) for complex objects, dictionaries, and question objects

### Communication Highlights

- Sign-in/register uses encrypted short messages and synchronization flags (`'1'` / `'0'`)
- Server sends available category names as comma-separated encrypted text
- Admin receives a generated 6-digit quiz code
- Questions and scoring dictionaries are sent via `pickle` + 4-byte length prefix
- Players send their current points back to server after each question
- Server sorts scoreboard descending by score and rebroadcasts

## Data Model and Storage

Two local SQLite databases are created automatically by server logic:

### 1) `Kahoot.db`

Table: `questions`
- `catName` (BLOB)
- `queName` (BLOB)
- `rAns` (BLOB)
- `ans1` (BLOB)
- `ans2` (BLOB)
- `ans3` (BLOB)
- `ans4` (BLOB)

Questions are seeded with `INSERT OR IGNORE` for categories:
- Wars
- Math
- Countries

### 2) `userdata.db`

Table: `users`
- `userName` (BLOB)
- `userPass` (BLOB)

Credentials are stored as encrypted values (not plaintext).

## Game Flow

### Admin Path

1. Launch client and choose `Sign In` or `Register`
2. Select one category and `Admin`
3. Receive quiz code
4. Share code with players
5. Press `START`
6. Control progression through question and scoreboard rounds
7. End screen announces winner

### Player Path

1. Launch client and authenticate
2. Select same category as admin and choose `Player`
3. Enter quiz code
4. Wait for admin to start
5. Answer timed questions
6. Earn points based on remaining time when correct
7. Receive live leaderboard updates

## Scoring Logic

- Each question starts with a 30-second timer
- If player chooses the correct answer before timeout:
  - Points added = remaining seconds
- Incorrect answer or timeout:
  - No points added
- Scoreboard is sorted descending by points on server side

## Requirements

### Python Version
- Recommended: Python `3.10+`

### Python Packages
- `customtkinter`
- `Pillow`
- `cryptography`
- `tkthread` (imported by client)

Install dependencies:

```bash
pip install customtkinter Pillow cryptography tkthread
```

### System Requirements
- Desktop environment with Tk support (for GUI)
- Localhost networking enabled

## How to Run

Open two terminals (or more for multiple players) in project root.

1. Start server:

```bash
python Server.py
```

2. Start an admin client:

```bash
python Client.py
```

3. Start one or more player clients:

```bash
python Client.py
```

Important:
- Server must be running before clients connect
- By default, host/port are hardcoded to:
  - Host: `127.0.0.1`
  - Port: `5001`

## Configuration Notes

Key constants appear in both `Server.py` and `Client.py`:
- `HOST = '127.0.0.1'`
- `PORT = 5001`

If changing network settings, update both files consistently.

## Known Issues and Technical Notes

1. `Client.py` currently sets `image_path` using an absolute machine-specific path.
   - If images do not load on your machine, switch this to a relative path under `images/`.

2. Database filename capitalization differs in code:
   - `Server.py` uses `Kahoot.db`
   - `classes_project.py` uses `kahoot.db`
   - On case-sensitive filesystems this can cause mismatches.

3. `pickle` is used for object transport.
   - Safe for trusted/local environments only.
   - Avoid exposing this protocol directly to untrusted networks.

4. Encryption uses a static key and IV in source code.
   - Fine for educational/demo use.
   - Not production-grade key management.

## Troubleshooting

### Client fails to connect
- Confirm server is running first
- Check that `HOST`/`PORT` match in both files
- Ensure no firewall/local policy blocks port `5001`

### Images not appearing
- Verify files exist in `images/`
- Update `image_path` in `Client.py` to use project-relative directory

### Login or category flow hangs
- This protocol depends on strict send/recv ordering and flags
- Restart both server and clients to re-sync state

### Database behavior seems inconsistent
- Delete local DB files and restart server to regenerate seed data:
  - `Kahoot.db`
  - `kahoot.db` (if created)
  - `userdata.db`

## Suggested Improvements

- Replace absolute asset path with robust relative path resolution
- Unify DB filename casing across all modules
- Add input validation (empty usernames, multi-selection guardrails)
- Add proper exception logging and protocol-level error responses
- Replace static crypto material with secure key management
- Add `requirements.txt`
- Add tests for protocol and scoring logic

## Educational Context

This repository appears to be a final networking course project (`project document PDF in Hebrew is included`).
It is a good learning example of combining GUI, sockets, SQLite, and threading in one end-to-end application.
