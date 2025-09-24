books=[]
def add_book():
 while True:
    user_want=input("do you wanr to add book (y/n)? ")
    if user_want =="y":
       title=input("Title: ")
       author=input("Author: ")
       category=input("category: ")
       price=float(input("Price: "))
       dic_books={
        "Title":title,
        "author":author,
        "category":category,
        "price":price
    }
       books.append(dic_books)
    elif user_want=="n": 
       break
    else:
       print("you should write 'y' for add books 'n' for no")  
 return books
def show_books():
    if not books:
       print("no books here")
    else:
       for book in books:
         print(f"Title: {book['Title']}, Author: {book['author']}, Category: {book['category']}, Price: {book['price']}")
         

def search_books():
   search_title=input("what is the name of the book you want : ")
   for book in books:
       if  search_title.lower() == book["Title"].lower():
         print(f"Title: {book['Title']}, Author: {book['author']}, Category: {book['category']}, Price: {book['price']}") 
         break
   else:
          print("not found")
               


def delete_books():
   delete_title=input("what is the book title you want to delete it: ")
   for book in books:
        if delete_title.lower() == book["Title"].lower():
            books.remove(book)
            print(f"{delete_title} has been deleted.")
            break
   else:
        print("Not found")



def edit_book():
   edit=input("enter title of book :")
   for book in books:
        if edit.lower() == book["Title"].lower():
           book["Title"]=input("Title: ")
           book["author"] =input("author: ")
           book["category"]=input("category")
           book[ "price"]=input("price" )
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
            delete_books()
         case '5':  
            edit_book() 
         case '0':
                print("Goodbye 👋")
                break    
         case _:
            print("choose right answer please")
menu()          