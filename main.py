import os

LINE = "HELLO IT IS MOM. I AM NOT SHOUTING, THE LETTERS CAME BIG. YOUR FATHER SAYS HI. HE IS STANDING RIGHT HERE."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
