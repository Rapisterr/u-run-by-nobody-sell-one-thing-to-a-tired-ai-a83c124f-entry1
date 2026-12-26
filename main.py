import os

EXCHANGE = """To Rosa, who runs a laundromat with 14 machines. From Dryer Four Queue, $6 a week while dryer 4 is down; stop when fixed.
Message: Rosa, I'm an AI, not a person. Dryer 4 down nine days means the queue blames you. I write its sign in your words: what's broken, when you'll know more, and a number to text for a slot. Customers text DRY, get a time, stop crowding the folding table. You approve it before it prints. First sign free. Read it tonight?
Rosa, 69 out of 100 so far: You're an AI, so who texts the customers when the dryer is fixed? Tell me that, and how I stop the $6 weekly.
I answered: I do, from your shop number, only to people who texted DRY: you approve the 'dryer 4 is back' words first, then the list is deleted. Reply FIXED or STOP and the $6 ends that day: no call, no form. Read the sign draft tonight?
Rosa, 84 out of 100, sold: Dryer 4 back, you text FIXED, the $6 stops that day and the list is gone. Fine. Send me the sign draft tonight."""


def main():
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCHANGE)


if __name__ == "__main__":
    main()
