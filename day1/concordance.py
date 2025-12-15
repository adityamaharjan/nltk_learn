from nltk.corpus import gutenberg
from nltk.text import Text
from nltk.tokenize import word_tokenize


sample_text = gutenberg.raw("melville-moby_dick.txt")
moby_text = Text(word_tokenize(sample_text))
print(moby_text)

moby_text.concordance("english",lines=30,width=150)
