# Bugs in the retail game

Bugs in *Die Hard: Nakatomi Plaza* (USA, 1.04) as it shipped, found while
we rebuild it. Each is a mistake in the code that a source change would
fix. This is a living list: add a bug when you find it, in the format
below, whether or not it is fixed yet.

The legacy build reproduces every one of them, on purpose: to compile to
the retail machine code is to compile its mistakes too. The **modern
build** (the `DIEHARDSRC_MODERN` define; `docs/MODERN.md`) fixes them:
each fix goes behind `#ifdef DIEHARDSRC_MODERN`, with the retail code kept
in the `#else`, so the legacy build does not change and continues to match
(`make progress`).

An entry that is fixed says so under its heading, with the file the fix is
in and its `docs/MODERN.md` item. An entry that is not fixed says why, or
which part of the tree it waits for.

Every binary here is a reconstruction (`docs/PLAN.md`). Thus list an entry
only where our function is byte-identical to the retail one at the
address it gives (`ext/tools/exematch.py`; for a string, the string is in
the retail image too): it tells what the retail code does, not a guess.
Addresses are those of the retail images (`build/reference.sh` extracts
them into `out/reference/`).

Many bugs of NOLF and AvP2 (nolfsrc's and avp2src's
`docs/RETAIL_BUGS.md`), above all those of the engine and of the
`lithshared` libraries, can be here too, because the engine is of the same
generation. Check each against the retail binary before you list it. Put
those that this game does not have at the end, so that nobody examines
them again.

**Fixed so far** (in the modern build): none yet.

## Format

```
### <What goes wrong, as a player or a programmer would say it>

<binary> <address> (<function>, <source file>). What the code does, and
what it must do; how it shows in the game, if it does.

Fixed in the modern build: <file>, MODERN.md <item>. (Or: not fixed, because ...)
```

## The bugs

(none listed yet)

## Bugs of NOLF and AvP2 that this game does not have

(none checked yet)
