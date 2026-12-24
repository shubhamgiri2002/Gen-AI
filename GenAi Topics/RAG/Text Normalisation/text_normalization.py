import re
class TextNormalization:
    def __init__(self,data):
        if type(data) == str:
            self.data = data
        else:
            print("Invalid data type")
            exit()
    def remove_html_tags(self)->str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>','',self.data)
        return self.data
    def remove_urls(self)->str:
        self.data = re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}','',self.data)
        return self.data
    def lower_case(self)->str:
        self.data = self.data.lower().strip()
        return self.data
    def expand_contraction(self)->str:
        import contractions
        self.data = contractions.fix(self.data)
        return self.data
    def handling_emojis(self)->str:
        import emoji
        try:
            option = int(input(
            '''Select option:
                Replace Emoji - Option 1
                Text Emoji - Option 2
            '''))
            if option == 1:
                self.data = emoji.replace_emoji(self.data,'')
                return self.data
            elif option == 2:
                self.data = emoji.demojize(self.data)
                return self.data
            else:
                raise ValueError("Invalid option")
        except Exception as e:
            print(f'Error: {e}')
    def correct_spelling(self)->str:
        from textblob import TextBlob
        self.data = TextBlob(self.data).correct()
        return self.data
    def remove_duplicate_contents(self)->str:
        data = []
        for sentence in self.data.split('\n\n'):
            if sentence not in data:
                data.append(sentence)
        self.data = ' '.join(data)
        return self.data
    def remove_punctuation(self)->str:
        import string
        self.data = re.sub(f'[{string.punctuation}]','',self.data)
        return self.data
    def remove_whitespace(self)->str:
        self.data = re.sub(r'\s+',' ',self.data)
        return self.data
    def tokenize(self)->str:
        import nltk
        from nltk.tokenize import word_tokenize,sent_tokenize
        self.data = sent_tokenize(self.data)
        return self.data

    def stemming(self)->str:
        from nltk.stem import PorterStemmer, SnowballStemmer, LancasterStemmer
        from nltk.tokenize import word_tokenize

        name = input("Enter stemmer name (porter/snowball/lancaster): ").lower().strip()

        if name == 'porter':
            stemmer = PorterStemmer()
        elif name == 'snowball':
            stemmer = SnowballStemmer('english')
        elif name == 'lancaster':
            stemmer = LancasterStemmer()
        else:
            print("Invalid stemmer name")
            return self.data

        words = word_tokenize(self.data)
        result = []
        for word in words:
            result.append(stemmer.stem(word))

        self.data = ' '.join(result)
        return self.data

    def lemmatization(self)->str:
        from nltk.stem import WordNetLemmatizer
        from nltk.tokenize import word_tokenize
        from nltk import pos_tag

        lemmatizer = WordNetLemmatizer()
        words = word_tokenize(self.data)
        result = []

        for word, tag in pos_tag(words):
            if tag.startswith('J'):
                pos = 'a'      # adjective
            elif tag.startswith('V'):
                pos = 'v'      # verb
            elif tag.startswith('R'):
                pos = 'r'      # adverb
            else:
                pos = 'n'      # noun
            result.append(lemmatizer.lemmatize(word, pos))

        self.data = ' '.join(result)
        return self.data