class FaylOperatsiyasi:
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
        self.fayl = None

    def __enter__(self):
        self.fayl = open(self.fayl_nomi, 'w')
        return self.fayl

    def __exit__(self, t, v, tb):
        if self.fayl:
            self.fayl.close()

# Misol:
with FaylOperatsiyasi('fayl.txt') as fayl:
    fayl.write('Bu matn faylga yoziladi.')
```

```python
class FaylOperatsiyasi:
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
        self.fayl = None

    def __enter__(self):
        self.fayl = open(self.fayl_nomi, 'r')
        return self.fayl

    def __exit__(self, t, v, tb):
        if self.fayl:
            self.fayl.close()

# Misol:
with FaylOperatsiyasi('fayl.txt') as fayl:
    matn = fayl.read()
    print(matn)
```

```python
class FaylOperatsiyasi:
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
        self.fayl = None

    def __enter__(self):
        self.fayl = open(self.fayl_nomi, 'a')
        return self.fayl

    def __exit__(self, t, v, tb):
        if self.fayl:
            self.fayl.close()

# Misol:
with FaylOperatsiyasi('fayl.txt') as fayl:
    fayl.write('Bu matn faylga qo\'shib yoziladi.\n')
```

```python
class FaylOperatsiyasi:
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
        self.fayl = None

    def __enter__(self):
        self.fayl = open(self.fayl_nomi, 'r')
        return self.fayl

    def __exit__(self, t, v, tb):
        if self.fayl:
            self.fayl.close()

# Misol:
with FaylOperatsiyasi('fayl.txt') as fayl:
    matn = fayl.read()
    fayl.seek(0)
    fayl.write('Matn yangilandi.')
    fayl.truncate()
    fayl.seek(0)
    print(fayl.read())
