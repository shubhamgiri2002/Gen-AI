class TextNormalisation:
    def __init__(self,data):
        if type(data) == str:
            self.data = data
        else:
            print('Invalid data type')
            exit()

    def remove_html_tags(self)->str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>','',self.data)
    def remove_url(self)->str:
        self.data = re.sub(r"https?://www\.[a-zA-Z0-9-]+\.[a-zA-Z]{2,}","",self.data)
    def lower_case(self)-> str:
        self.data = self.data.lower().strip()
    def expand_contractions(self)->str:
        import constractions
        self.data = contractions.fix(self.data)

    def handaling_emojis(self)->str:
        try:
            option = int(input(
                '''select option
                Replace emoji- option 1
                text emoji - option 2'''
            ))
            if option == 1:
                self.data = emoji.replace_emoji(self.data,'')
            elif option == 2:
                self.data = emoji.demoji(self.data)
            else:
                raise ValueError('Invalid option')
        except Exception as e:
            print(f'Error :{e}')
    def correct_spelling(self)->str:
        from Textblob import TextBlob
        self.data = str(TextBlob(self.data).correct())
    def remove_punctuation(self)->str:
        import string
        self.data = re.sub(f'[{data}]','',self.data)


