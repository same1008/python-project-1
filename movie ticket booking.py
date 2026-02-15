class MovieTicketBooking: 
      
    def __init__ (self): 
        # movies with base ticket price
        self.movies = {
            "The Ramayana": 110,
            "The Mahabharat": 90,
            "Boyka: undisputed": 70,
            "Mr. Bean's Holiday" : 50,
            "The thriller" : 30
        }

        # Seats types with extra price     
        self.seats_type = {
            "Balcony": 300,
            "Middle": 200,
            "Lower": 110,
            "Corner":250
        }
        
    def display_movies(self):
            print("\n Available Movies:")
            for movie, price in self.movies.items():
                print(f"{movie} - Ticket price: {price}")
            
    def display_seat_type(self):
            print("\n seat types:")    
            for seat, price in self.seats_type.items():
                print(f"{seat} - {price}")
    
    def book_ticket(self):
        self.display_movies()
        movie = input ("\n  Enter movie name exactly:")
        
        if movie not in self.movies:
            print("Movie not found!")
            return

        self.display_seat_type()
        seat = input ("\n Enter seat type exactly:")
        
        if seat not in self.seats_type:
            print(" seat type not found!")
            return
        
        tickets = int(input("enter number of ticket: "))
        
        total_bill = (self.movies[movie] + self.seats_type[seat]) * tickets    

        print("\n BOOKING CONFIRMED ")
        print("-------------------- ")
        print("movie       :", movie)
        print("seat type   : ", seat)
        print("tickets     :", tickets)
        print("total bill  :", total_bill)
        print("----------------------")

    def menu(self):
        while True:
            print("\n=== MOVIE TICKET BOOKING ===")
            print("1. Display Movies")
            print("2. Display seat type")
            print("3. Book Ticket")
            print("4. Exit")

            choice = input("enter your choice(1-4):")
          
            if choice == "1":
                self.display_movies()
            
            elif choice == "2":
                self.display_seat_type()

            elif choice == "3":
                self.book_ticket()

            elif choice == "4":
                print("\n THANKS FOR VISITING CODING CINEMA ")
                break
            else:
                 print("Invalid choice!")
                 
                 
# -------- PROGRAM START --------
print("\n\t:- Welcome to your Coding Cinema :-\n")
booking = MovieTicketBooking()
booking.menu()
                       
