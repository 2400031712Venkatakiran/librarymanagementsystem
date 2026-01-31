from contextlib import nullcontext


class Book:
    def __init__(self,book_id,title,author):
        self.book_id=book_id
        self.title=title
        self.author=author

    def display(self):
        print(f" {self.book_id} and title is {self.title} author {self.author}")
class Member:
    def __init__(self,member_id,name):
        self.member_id=member_id
        self.name=name
    def display(self):
        print(f"Member id is{self.member_id} and name is {self.name}")
class LoanRecord:
    def __init__(self,book,member):
        self.Book=book
        self.Member=member
        self.days_issued=1
    def extend_days(self,extra_days):
        self.days_issued+=extra_days
    def calculate_fine(self):
        fine=((self.days_issued)-7)*5
        return fine
class LibraryManager:
    def __init__(self):
        self.loan_records={}
    def issue_book(self,book,member):
        self.loan_records[book.book_id]=LoanRecord(book,member)
        return "book issued"
    def return_book(self,book_id):
        if book_id in self.loan_records:
            del self.loan_records[book_id]
        return "book returned"
    def extend_loan(self,book_id,extra_days):
        if book_id in self.loan_records:

            self.loan_records[book_id].extend_days(extra_days)
        return "loan was extended"

    def show_loans(self):
        for i in self.loan_records:
            loan=self.loan_records[i].calculate_fine()
            print(loan)
        if not(self.loan_records):
            print("no records")

def main():
    manager=LibraryManager()
    books={}
    members={}
    while True:
        print("1. Add Book\n2. Add Member\n3. Issue Book\n4. Extend Loan\n5. Return Book\n"
              "6. Show All Loans\n7. Exit")
        choice=int(input("Enter the choice"))
        if choice==1:
            book_id=int(input("Enter the book id"))
            title=input("enter title of the book")
            author=input("enter the author name")
            books[book_id]=Book(book_id,title,author)
        elif choice==2:
            member_id=int(input("Enter the member id"))
            name=input("Enter the name of the member")
            members[member_id]=Member(member_id,name)
        elif choice==3:
            book_id=int(input("enter the book id"))
            member_id=int(input("enter the member id"))
            issued=manager.issue_book(books[book_id],members[member_id])
            print(issued)
        elif choice==6:
            manager.show_loans()
        elif choice ==5:
            book_id=int(input("enter the book id"))
            print(manager.return_book(book_id))
        elif choice==4:
            book_id=int(input("enter the book id"))
            extra_days=int(input("enter the days to extend"))
            print(manager.extend_loan(book_id,extra_days))
        elif choice==7:
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    main()
