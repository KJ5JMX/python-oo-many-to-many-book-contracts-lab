class Author:
    def __init__(self, name):
        self.name = name
        

    def contracts(self):
        return [contract for contract in Contract.all if contract.author is self]

    def books(self):
        seen = set()
        out = []
        for contract in self.contracts():
            if contract.book not in seen:
                out.append(contract.book)
                seen.add(contract.book)
        return out
    
    def sign_contract(self, book, date, royalties):
        return Contract(self, book, date, royalties)
        
    
    def total_royalties(self):
        return sum(contract.royalties for contract in self.contracts())
    
class Book:
    all = []


    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    def contracts(self):
        return [contract for contract in Contract.all if contract.book is self]
    

  
    def authors(self):
        seen = set()
        out = []
        for contract in self.contracts():
            if contract.author not in seen:
                out.append(contract.author)
                seen.add(contract.author)
        return out
    
    

    



class Contract:
    all = []


    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, author):
        if not isinstance(author, Author):
            raise Exception("author must be Author")
        self._author = author

    #book
    @property
    def book(self):
        return self._book
    
    @book.setter
    def book(self, book):
        if not isinstance(book, Book):
            raise Exception("book must be Book")
        self._book = book
    
    #data
    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self, date):
        if not isinstance(date, str):
            raise Exception("date must be string")
        self._date = date
    
    #royalties
    @property
    def royalties(self):
        return self._royalties
    
    @royalties.setter
    def royalties(self, royalties):
        if not isinstance(royalties, int):
            raise Exception("royalties must be number")
        self._royalties = royalties

    @classmethod
    def contracts_by_date(cls, date):
        return [contract for contract in cls.all if contract.date == date]