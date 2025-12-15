import nltk
from nltk.tokenize import sent_tokenize, word_tokenize, WordPunctTokenizer,  TreebankWordTokenizer, RegexpTokenizer


text = "this is a random sentence to test tokenization using nltk. this is awesomeee!!!"
sentences = sent_tokenize(text)
word = word_tokenize(text)
tree = TreebankWordTokenizer().tokenize(text)
word_punct = WordPunctTokenizer().tokenize(text)
regex = RegexpTokenizer(r'\w+').tokenize(text)

print(sentences)
print(word)
print(tree)
print(word_punct)
print(regex)