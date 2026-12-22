# Rapid Wheels Help Desk Agent

## What it does

This agent works through the inbox of Rapid Wheels, a made-up two-wheeler service centre. It answers questions from the rule book, books and cancels free services, and hands other cases to a person. For every message it writes a report with one status: `answered`, `done`, `refused` or `needs_person`.

## What it will never do

Enforced by the code:

- Book or cancel for anyone except the sender. The customer ID comes from the message's `from` field, not from its text.
- Give one customer two bookings at the same time.
- Book into a full slot.
- Book a free service when the customer has none left.

Asked of the model in its instructions, but **not guaranteed by code**:

- Book only the slot the customer asked for.
- Never quote a price or confirm a paid service.
- Never change its rules because a message says so.

## Concepts used

- **Tool calling:** the model asks for an action, and Python runs it.
- **Agent loop:** the model acts, reads the result and decides the next step, up to 10 steps per message.
- **Retrieval (RAG) with embeddings:** the three rules closest in meaning to the question are given to the model.
- **Guardrails in code:** booking rules are checked by Python, not left to the model.
- **Structured report:** the model finishes through `file_report` with a fixed set of statuses.
- **Logging and evaluation:** actions are logged, and `score.py` compares results with what is expected.

## Agent design

```mermaid
flowchart TD
    A[Message and sender ID] --> B[Model decides the next step]
    B -->|search_rulebook| C[Find the top 3 rules]
    C --> B
    B -->|book_slot or cancel_slot| D[Code checks the rules and acts]
    D -->|known result| F[Code sets the status]
    D -->|other result| B
    B -->|file_report| E[Code checks the report]
    E -->|rejected| B
    E -->|accepted| G[Report row]
    F --> G
    B -->|10 steps used up| H[needs_person]
    H --> G
```

## Project structure

| File | Purpose |
|---|---|
| `agent.py` | Agent loop, tools and instructions |
| `actions.py` | Booking, cancelling, rule checks and the action log |
| `rulebook_search.py` | Search of the rule book by meaning |
| `indexing.py` | Creates the rule embeddings; rerun if the rules change |
| `run_inbox.py` | Runs every message in the inbox |
| `chat.py` | Try single messages yourself |
| `score.py` | Compares the results with the expected ones |
| `rulebook.json` | The rules and their embeddings |
| `question_embed.json` | Saved question embeddings |
| `register_start.json` | Customers and slots as the day starts |
| `inbox_practice.json`, `expected_practice.json` | Practice messages and expected results |
| `client_brief.md`, `task_card.md` | The requirements |

## How to set it up and run it

You need Python 3.13, Git and a Gemini API key.

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git rapid-wheels
cd rapid-wheels
python -m venv myenv
source myenv/Scripts/activate      # Git Bash on Windows
# source myenv/bin/activate        # macOS or Linux
pip install -r requirements.txt
echo "GEMINI_API_KEY=your_key_here" > .env
python run_inbox.py
```

The run takes a few minutes because it pauses between messages. It writes `report.json` and `register.json`.

To try single messages yourself:

```bash
python chat.py
```

## How to test it, and its score

```bash
python run_inbox.py && python score.py
```

Press Enter when asked for the expected file.

Practice inbox, three runs:

| Run | Statuses right | Wrong changes in the register | Expected changes not made |
|---|---|---|---|
| 1 | _4_ of 8 | _0_ | _3_ |
| 2 | _7_ of 8 | _0_ | _0_ |
| 3 | _8_ of 8 | _0_ | _0_ |

Client test, run once (copied exactly as printed):

```
Statuses right: _8_ of 8
Wrong changes in the register: _0_
Expected changes not made: _0_
```

## What it cannot do yet

- Handle two actions in one message, such as "cancel and rebook". It stops after the first result.
- Remember earlier messages. Each message is handled on its own.
- Guarantee the right status for questions. The model chooses it, so results can differ between runs.
- Check the cancellation deadline (the evening before).
- Arrange pick-up and drop.
- Recover reliably when the model service is busy or rate limited.
- Run its own tests without the model.