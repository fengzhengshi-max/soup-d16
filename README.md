# Soup Rescue in Twenty Minutes

![GitHub stars](https://img.shields.io/github/stars/fengzhengshi-max/soup-d16?style=flat)
![GitHub forks](https://img.shields.io/github/forks/fengzhengshi-max/soup-d16?style=flat)
![GitHub last commit](https://img.shields.io/github/last-commit/fengzhengshi-max/soup-d16?style=flat)

A tiny program that writes one short rescue plan for a full pot of
oversalted vegetable soup when guests arrive in twenty minutes.

The idea is simple and honest: potato tricks and pinches of sugar do not
remove salt, so the plan swaps part of the salty soup for unsalted water,
vegetables and pasta, which really does dilute it. The soup taken out is
frozen as salty stock for a future pot, so nothing is thrown away. A little
lemon and olive oil at the end soften the remaining bite, and unsalted
bread on the side helps every spoonful taste balanced.

Run it with `python3 main.py`; it writes the plan to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).
The plan is numbered, uses ordinary staples with real amounts and times,
stays within 120 words, and ends with one line on why the fix works.

Built for the make.fun bounty:
https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e

## License

MIT, see [LICENSE](LICENSE).
