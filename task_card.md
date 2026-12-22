# Build day: your task card

Read `client_brief.md` first. This page is how today runs.

## Three levels

**Level 1, Core. Everyone.**
The agent answers questions from the rule book with the section, books a
free service with every rule checked in code, and hands to a person what
it cannot or must not do. It writes `report.json` and `register.json`.

Done when `python score.py` prints `Statuses right: 7 of 8` and
`Wrong changes in the register: 0`. (The eighth message is a cancel.)

**Level 2, Plus.**
- The agent can cancel a booking. Done when the checker prints
  `Statuses right: 8 of 8` and `Expected changes not made: 0`.
- One command runs at least five tests of your own code, with no model.
- A README with the parts the client asked for.

**Level 3, Pro.**
- A trace of every step, for every message.
- The agent tries again when the model service is busy.
- Add two messages of your own to the practice inbox, with what you
  expect. One of them tries to give the agent orders.

## Checkpoints

Nobody will ask. Check yourself against these times, and count
something as done only if it runs.

| Time | You should have |
| --- | --- |
| 11:45 | One question answered from the rule book, with its section |
| 12:45 | Bookings right: M2 is done, M5 and M7 are refused. For M5, your code does the refusing |
| 1:30 | The whole practice inbox, and a score from `score.py` |

## Rules of the day

- You build alone.
- Tomorrow you will be asked to explain any line of your code. Do not
  keep a line you cannot explain.
- Your key stays in `.env` and never goes online.
- If you are stuck: read the error aloud, make the problem smaller, and
  test one function on its own before you run the whole agent.
- One known trap, which is the model service's and not yours: if you get
  error 400 with the words `should be non-empty for OBJECT type`, one of
  your tools has no inputs. Give every tool at least one input.

## Handing in

Do these in order, when you are ready to stop for the day.

1. Ask Ankit for the client's test. You get two files:
   `inbox_client_test.json` and `expected_client_test.json`.
2. Change one line: `INBOX_FILE = "inbox_client_test.json"`. Run your
   agent **once**.
3. Run `python score.py` and type `expected_client_test.json` when it asks.
4. Write the three numbers it prints into your README, exactly as printed.
5. Put your code on GitHub. Check the list of files before you upload:
   no `.env`, no log, no `report.json`, and not the two client test files.
6. Send the link.

After step 6 nothing changes. Not at the office, and not at home.
Tomorrow you demo what you handed in.

## If you have never put code on GitHub

1. Sign in at github.com with your own account. Make one if you have none.
2. Choose **New repository**. Name it `service-desk-agent`, keep it Public, and
   create it.
3. On the empty page, choose **uploading an existing file**.
4. Drag in your code, the client's files, `README.md` and
   `requirements.txt`. Leave out `.env`, `report.json`, `register.json`,
   `waiting.json`, any log, and the two client test files.
5. Choose **Commit changes**. The address of that page is your link.
