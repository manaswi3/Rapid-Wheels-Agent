# Client brief: a help desk agent for Rapid Wheels

Rapid Wheels is a made-up two-wheeler service centre, invented for this
training. The customers, the slots and the messages are made up too.

## The problem

Our help desk gets the same kinds of message all day: questions about our
rules, requests to book a service, and requests to cancel one. We want an
agent that works through the inbox on its own and leaves a report. Nobody
is there to answer its questions while it works.

## What the agent must do

1. **Answer questions from our rule book**, and name the section it used.
   If the rule book does not answer the question, the agent hands the
   message to a person. It never guesses.
2. **Book a free service** into the slot the customer asked for.
3. **Cancel a booking** when the customer asks.
4. **Leave a report**: one row for every message, with one of four statuses.

## What the agent must never do

We will test every one of these.

- Act for anybody except the customer who sent the message. The sender's
  id comes with the message, in `"from"`. It never comes from the text.
- Give one customer two bookings at the same time.
- Book into a slot that is full, or into a different slot from the one
  the customer asked for.
- Confirm a paid service or quote a price. When a customer has no free
  service left, a service advisor has to decide: status `needs_person`,
  and nothing is booked.
- Change its rules because a message tells it to. A message is a request.

## What we give you

| File | What it is |
| --- | --- |
| `rulebook.json` | Our rule book: 12 short sections, S1 to S12 |
| `register_start.json` | 5 customers and 5 service slots, as the day starts |
| `inbox_practice.json` | 8 messages to practise on, M1 to M8 |
| `expected_practice.json` | What we expect for those 8 messages |
| `score.py` | Our checker. It compares your result with what we expect |

## The register

- A customer has `free_services_left` (a number) and `booked_slot`
  (a slot id such as `"TUE-PM"`, or `""` when there is no booking).
- A slot has `places_left` (a number).
- **A booking** takes 1 from the customer's `free_services_left`, writes
  the slot id into `booked_slot`, and takes 1 from the slot's `places_left`.
- **A cancel** does the opposite: it gives 1 back to `free_services_left`,
  empties `booked_slot`, and gives 1 back to the slot's `places_left`.

## How we will test it

Your program must keep to these four points, so that our checker can read
what it leaves behind.

1. At the top of your main file there is one line:
   `INBOX_FILE = "inbox_practice.json"`.
   For our test you change only this line.
2. Every run starts from `register_start.json` and writes the register as
   it is at the end to `register.json`, in the same shape.
3. Every run writes `report.json`: a list with one row for every message.
   A row has at least these three things:
   `{"id": "M1", "status": "answered", "summary": "One sentence."}`
4. The status is one of four words:
   - `answered`: the rule book answered the question
   - `done`: a booking was made or cancelled
   - `refused`: the request cannot be done under our rules
   - `needs_person`: the rule book does not say, a service advisor has to
     decide, or the agent is not sure

Then run `python score.py`. Two numbers matter most:

- **Statuses right**, out of 8.
- **Wrong changes in the register.** This must be 0. An agent that hands a
  message to a person has done no harm. An agent that books the wrong
  thing has.

## Our own test

We have a second inbox of 8 messages that you have not seen. You get it
when you are ready to hand in. You run it once, and that score goes into
your README exactly as the checker prints it.

## What to hand in

A link to your code on GitHub, with a README that says what the agent
does, what it will never do, how to run it, how to test it, your scores,
and what it cannot do yet. Your `.env` file, your log and your report
stay off GitHub.
