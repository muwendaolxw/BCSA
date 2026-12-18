"""Synthetic example. No study data are required."""
from policy77 import allocate


def role(p, u, use=True):
    return dict(p=p, u=u, use=use)


batch = {
    "A": [role(.1, .9), role(.1, .9)],
    "B": [role(.3, .8), role(.8, 1, False)],
}

for joint, name in [(True, "BCSA"), (False, "BCSA-L")]:
    print(name, allocate(batch, budget=2, joint=joint))
