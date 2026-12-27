# Shared menu. Already wired up. Change it together, through a pull request.
from storage import load_tickets, new_ticket, save_tickets
from queue_report import build_queue, show_queue, show_stats, export_queue

PATH = "data/tickets.txt"
tickets = load_tickets(PATH)

while True:
    print("\n=== TicketTriage ===")
    print("1. Show work queue")
    print("2. Filter by category")
    print("3. Add a new ticket")
    print("4. Statistics")
    print("5. Export queue")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        show_queue(build_queue(tickets))
    elif choice == "2":
        name = input("Category: ").strip().lower()
        show_queue(build_queue(tickets), name)
    elif choice == "3":
        new_ticket(tickets, input("Customer message: "))
        save_tickets(PATH, tickets)
    elif choice == "4":
        show_stats(build_queue(tickets))
    elif choice == "5":
        export_queue("output/queue.txt", build_queue(tickets))
        print("Saved to output/queue.txt")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
