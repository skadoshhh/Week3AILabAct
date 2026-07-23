# Function para suriin ang borrowing eligibility
def check_borrowing(overdue_books, status):
    # Sinusuri muna ang overdue_books bago ang status (Priority Check)
    if overdue_books:
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    elif status == "active":
        return "Borrowing allowed"
    else:
        return "Not allowed: invalid status"

def library_kiosk():
    successful_borrowers = 0
    
    print("=== Welcome to Aliah's Interactive Library Kiosk ===")
    
    while True:
        # 1. Kunin ang pangalan ng estudyante
        name = input("\nEnter your name (or type 'exit' to quit): ").strip()
        
        # Pag-exit sa loop
        if name.lower() == 'exit':
            break
            
        # 2. Kunin at i-handle ang input variations gamit ang .lower() at .strip()
        overdue_input = input("Do you have overdue books? (yes/no): ").strip().lower()
        has_overdue = (overdue_input == "yes")
        
        status_input = input("What is your borrower status? (active/suspended): ").strip().lower()
        
        # 3. Tawagin ang function at kuning ang resulta
        result = check_borrowing(has_overdue, status_input)
        
        if result == "Borrowing allowed":
            # Kunin ang bilang ng gustong hiramin
            try:
                requested_books = int(input("How many books would you like to borrow?: "))
                
                # Handling Edge Cases: 0 o negative na libro
                if requested_books <= 0:
                    print("⚠️ Invalid request. You must borrow at least 1 book.")
                else:
                    # Cap at 3 books at mag-warning kung higit sa 3
                    if requested_books > 3:
                        print("⚠️ Warning: You can only borrow a maximum of 3 books at a time.")
                        allowed_books = 3
                    else:
                        allowed_books = requested_books
                        
                    print(f"✅ Borrowing allowed! You have successfully borrowed {allowed_books} book(s).")
                    successful_borrowers += 1

            except ValueError:
                print("⚠️ Invalid input. Please enter a valid number of books.")
        else:
            # Ipakita ang dahilan kung bakit hindi pwede hiramin
            print(f"❌ {result}")

    # 5. Tally summary sa dulo ng session
    print("\n==========================================")
    print(f"Kiosk session ended. Total successful borrowers today: {successful_borrowers}")
    print("==========================================")

# Patakbuhin ang Kiosk
if __name__ == "__main__":
    library_kiosk()