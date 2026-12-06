room_numbers = { #stores the room number, course number is the key
    "CSC101": "3004", #room for CSC101
    "CSC102": "4501", #room for CSC102
    "CSC103": "6755", #room for CSC103
    "NET110": "1244", #room for NET110
    "COM241": "1411", #room for COM241
} #end of room_numbers

instructors = { #stores the instructor, course number is the key
    "CSC101": "Haynes", #instructor for CSC101
    "CSC102": "Alvarado", #instructor for CSC102
    "CSC103": "Rich", #instructor for CSC103
    "NET110": "Burke", #instructor for NET110
    "COM241": "Lee", #instructor for COM241
} #end of instructors

meeting_times = { #placeholder times, allowed by the professor
    "CSC101": "8:00 AM", #time for CSC101
    "CSC102": "9:00 AM", #time for CSC102
    "CSC103": "10:00 AM", #time for CSC103
    "NET110": "11:00 AM", #time for NET110
    "COM241": "12:00 PM", #time for COM241
} #end of meeting_times

course = input("Enter a course number (e.g., CSC101): ").strip().upper() #gets the course number and cleans up the input

if course in room_numbers: #all three dictionaries share the same keys, so one check covers them
    print(f"Course: {course}") #shows the course number
    print(f"Room Number: {room_numbers[course]}") #looks up the room number
    print(f"Instructor: {instructors[course]}") #looks up the instructor
    print(f"Meeting Time: {meeting_times[course]}") #looks up the meeting time
else: #course number was not found
    print(f"Sorry, {course} was not found. Please check the course number and try again.") #friendly error message