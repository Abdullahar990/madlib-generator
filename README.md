# Madlib generator

Asks for words, fills them into the placeholders of `story.txt` and prints the story.

**More:** https://m-abdullah-ab.vercel.app/notebooks

## Run it

```sh
python main.py
```

It reads `story.txt` from the folder of `main.py`.

## Tests

```sh
pip install pytest
pytest
```

Tested: finding and replacing placeholders, and a full run with typed answers.

## Limits

- One story. Edit `story.txt` to change it.
- A placeholder that appears several times, such as `<adjective>`, gets the same word each time.
