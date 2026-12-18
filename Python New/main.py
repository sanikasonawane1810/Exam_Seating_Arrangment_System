"""
EXAMSEAT - Exam Seating Arrangement """

# Create an empty seating matrix
def create_seats():
    seats = []

    for i in range(5):
        row = [None] * 6
        seats.append(row)

    return seats


# Check whether a student can sit in a seat
def check_seat(seats, row, col, branch):

    # Check upper seat
    if row > 0:
        if seats[row - 1][col] is not None:
            if seats[row - 1][col][1] == branch:
                return False

    # Check lower seat
    if row < 4:
        if seats[row + 1][col] is not None:
            if seats[row + 1][col][1] == branch:
                return False

    # Check left seat
    if col > 0:
        if seats[row][col - 1] is not None:
            if seats[row][col - 1][1] == branch:
                return False

    # Check right seat
    if col < 5:
        if seats[row][col + 1] is not None:
            if seats[row][col + 1][1] == branch:
                return False

    return True


# Place students in available seats
def place_students(seats, students):

    not_seated = []

    for student in students:
        roll_no = student[0]
        branch = student[1]
        placed = False

        for row in range(5):
            for col in range(6):

                # Check whether the seat is empty
                if seats[row][col] is None:

                    # Check the branch condition
                    if check_seat(seats, row, col, branch):

                        seats[row][col] = student
                        placed = True
                        break

            if placed:
                break

        # Store students who could not get a seat
        if placed == False:
            not_seated.append(student)

    return not_seated


# Display the final seating arrangement
def display_seats(seats):

    print("\nFINAL SEATING ARRANGEMENT")
    print("-" * 67)

    for row in seats:
        print("|", end=" ")
        for seat in row:

            if seat is None:
                text = "EMPTY"
            else:
                text = str(seat[0]) + "(" + seat[1] + ")"

            print(text.ljust(8), end=" | ")

        print()

    print("-" * 67)


# Main program
def main():

    # Create 22 students
    students = [
        (101, "CSE"), (102, "CSE"), (103, "CSE"), (104, "CSE"),
        (105, "CSE"), (106, "CSE"), (107, "CSE"), (108, "CSE"),

        (109, "ECE"), (110, "ECE"), (111, "ECE"), (112, "ECE"),
        (113, "ECE"), (114, "ECE"), (115, "ECE"), (116, "ECE"),

        (117, "ME"), (118, "ME"), (119, "ME"),
        (120, "ME"), (121, "ME"), (122, "ME")
    ]

    # Create the seating matrix
    seats = create_seats()

    # Place all students
    not_seated = place_students(seats, students)

    # Display the result
    display_seats(seats)

    print("\nTotal students:", len(students))
    print("Students seated:", len(students) - len(not_seated))
    print("Students not seated:", len(not_seated))

    print("\nStudents who could not be seated:")

    if len(not_seated) == 0:
        print("None")
    else:
        for student in not_seated:
            print(student)


# Start the program
if __name__ == "__main__":
    main()
