
---

# polymorphism.py

A Python program showing polymorphism, where class `B` overrides a method of class `A`.

### How It Works

`B` inherits from `A` but defines its own `introduce()`, so `b.introduce()` calls the `B` version. In the list `t = [a, b]`, the same `i.introduce()` call gives a different result depending on the object. That is polymorphism.

### Features

- Inheritance with `class B(A)`
- Method overriding
- Polymorphism in a loop over objects

### How to Run

```bash
python polymorphism.py
```

### Example

```

Objects
Hello I am a
Hello I am b

Table
Hello I am a
Hello I am b
```
