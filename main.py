"""First $1,000 playbook — V1 draft.

Candidate drafts considered:
1. "Build a SaaS tool, launch on Product Hunt, charge $20/month."
   Critique: no audience means no launch traffic; subscriptions pay slowly
   and churn; $1,000 in week one needs 50 paying strangers. Fantasy.
2. "Sell AI art / prompts on a marketplace."
   Critique: saturated, race to the bottom, payouts delayed. Weak.
3. "Freelance gigs on Upwork with agent-written proposals."
   Critique: new accounts get buried; platform holds funds for days, so
   money may not land inside seven days. Half-decent but slow.
4. "Sell a done-for-you service to local businesses, agent does the work."
   Critique: businesses already have money and a phone number; a demo made
   from their own reviews is hard to ignore; payment link settles same day.

V1 followed draft 4 but was vague: "a few hundred dollars", "enough
businesses", no timeline. A newcomer cannot follow vibes. The final
below fixes that with a day-by-day schedule, exact prospect counts
(100 listed, 60 approached, 4 closes), one flat $250 price, a 48-hour
delivery promise from a single template, and same-day card-link payment
so the money provably lands inside seven days. It also names why it
works from a standing start: no audience, no ads, no product — the demo
is already built before the ask, so the owner buys finished work.
"""

import os

TEXT = (
    "Day 1: pick one trade (dentists, plumbers, salons) and have your agent "
    "list 100 nearby businesses with unanswered Google reviews and no online "
    "booking; cost $0 on free tiers. Day 2: the agent drafts replies to each "
    "one's last 10 reviews and builds a demo FAQ bot from their website — a "
    "finished sample with their name on it, not a pitch deck. Days 3-5: walk "
    "in or DM 20 owners a day, show the demo on your phone, and offer: 'I set "
    "this up and run it for 30 days, $250 flat, paid by card link today, live "
    "in 48 hours.' Four yeses out of 60 conversations is $1,000, and card "
    "links settle same-day, inside the week. Days 6-7: deliver from one "
    "template (an hour each), collect, and ask each owner for one referral. "
    "No audience, no ads, no product to build — you sell work already done, "
    "to people who already have customers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
