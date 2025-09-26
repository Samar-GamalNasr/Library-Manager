books=[]
def print_book(book):
    print(f"Title: {book['title']}, Author: {book['author']}, Category: {book['category']}, Price: {book['price']}")



def add_book():
       title=input("Title: ")
       author=input("Author: ")
       category=input("category: ")
       price=float(input("Price: "))
       dic_books={
        "title":title,
        "author":author,
        "category":category,
        "price":price
    }
       books.append(dic_books)
       print("Book added successfully ✅")

def show_books():
    if not books:
       print("no books here")
    else:
       for book in books:
         print_book(book)
         

def search_book(title):
   results = []
   for book in books:
        if title.lower() in book["title"].lower(): 
         results.append(book)
   return results
               
def search_books():
    search_title = input("What is the name of the book you want: ")
    results = search_book(search_title)
    if results:
        for book in results:
            print_book(book)
    else:
        print("Not found")

def delete_book(title):
    for book in books:
        if title.lower() in book["title"].lower():
            books.remove(book)
            return True
    return False  

def delete_book_interactive():
   delete_title=input("what is the book title you want to delete it: ")
   if delete_book(delete_title):
            print(f"{delete_title} has been deleted.")        
   else:
        print("Not found")



def edit_book():
   edit=input("enter title of book :")
   for book in books:
        if edit.lower() == book["title"].lower():
           book["title"]=input("Title: ")
           book["author"] =input("author: ")
           book["category"]=input("category: ")
           book[ "price"]=float(input("price= " ))
           print("Book updated successfully ✅")
           break
   else:
    print("Not found")

def menu():
   while True:
      print("\n\t Hello in library manager  \n")
      print("1- add books")
      print("2- show books")
      print("3- search books")
      print("4- delete books")
      print("5- edit book")
      print("0- exit")
      choose=input("Enter the number of prosses you want: ")
      match choose:
         case '1':
            add_book()
         case '2' :
            show_books()
         case '3':
            search_books()  
         case '4':
            delete_book_interactive()
         case '5':  
            edit_book() 
         case '0':
                print("Goodbye 👋")
                break    
         case _:
            print("choose right answer please")
menu()          