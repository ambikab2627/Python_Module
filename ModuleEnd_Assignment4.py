feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],

    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj',
             'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],

    'Feedback': [
        ' Very GOOD Service!!!',
        'poor support, not happy ',
        'GREAT experience! will come again.',
        'okay okay...',
        ' not BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],

    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}

print("Preloaded Feedback Data:")
print(feedback_data)


# Ask how many feedbacks the user wants to add
n = int(input("How many more feedbacks do you want to add? "))

# Add new feedback details
for i in range(n):
    print("\nEnter Feedback Details:")

    name = input("Enter Name: ")
    feedback = input("Enter Written Feedback: ")

    rating = int(input("Enter Rating (1-5): "))

    # Validate rating
    while rating < 1 or rating > 5:
        print("Invalid rating! Please enter between 1 and 5.")
        rating = int(input("Enter Rating (1-5): "))

    # Automatically increment serial number
    s_no = len(feedback_data['S_No']) + 1

    # Append data into dictionary
    feedback_data['S_No'].append(s_no)
    feedback_data['Name'].append(name)
    feedback_data['Feedback'].append(feedback)
    feedback_data['Rating'].append(rating)

print("\nNew feedbacks added successfully!")

# Display updated feedback data
print(feedback_data)





# Clean all feedback entries

for i in range(len(feedback_data['Feedback'])):

    # Convert feedback to lowercase
    feedback = feedback_data['Feedback'][i].lower()

    # Remove punctuation
    feedback = feedback.replace('.', '')
    feedback = feedback.replace(',', '')
    feedback = feedback.replace('!', '')
    feedback = feedback.replace('?', '')

    # Remove extra spaces and leading/trailing spaces
    feedback = ' '.join(feedback.split())

    # Update the cleaned feedback in the dictionary
    feedback_data['Feedback'][i] = feedback

print("Cleaned Feedback Entries:")

for feedback in feedback_data['Feedback']:
    print(feedback)

    # Function to count how many feedbacks contain a word

def count_word_in_feedbacks(word):
    count = 0

    for feedback in feedback_data['Feedback']:
        if word.lower() in feedback.lower().split():
            count += 1

    return count

# Count specific words
good_count = count_word_in_feedbacks("good")
poor_count = count_word_in_feedbacks("poor")
excellent_count = count_word_in_feedbacks("excellent")


# Display results
print("Word Count Insights:")
print("Feedbacks containing 'good':", good_count)
print("Feedbacks containing 'poor':", poor_count)
print("Feedbacks containing 'excellent':", excellent_count)




# Step 5: Final Summary and Insights

# 1. Display final cleaned feedback data
print("\n----- FINAL CLEANED FEEDBACK DATA -----")
print(feedback_data)


# 2. Calculate average rating
total_rating = sum(feedback_data['Rating'])
total_feedbacks = len(feedback_data['Rating'])

average_rating = total_rating / total_feedbacks

print("\nAverage Rating:", round(average_rating, 2))


# 3. Find feedback with the longest comment
longest_feedback = ""
max_words = 0
longest_name = ""

for i in range(len(feedback_data['Feedback'])):

    feedback = feedback_data['Feedback'][i]
    word_count = len(feedback.split())

    if word_count > max_words:
        max_words = word_count
        longest_feedback = feedback
        longest_name = feedback_data['Name'][i]

print("\n----- LONGEST FEEDBACK -----")
print("Customer Name:", longest_name)
print("Feedback:", longest_feedback)
print("Word Count:", max_words)


# 4. Find unique words across all feedbacks
unique_words = set()

for feedback in feedback_data['Feedback']:
    words = feedback.split()

    for word in words:
        unique_words.add(word)

print("\n----- UNIQUE WORDS -----")
print(unique_words)


# 5. OPTIONAL: Sort feedbacks by rating (highest to lowest)

sorted_feedbacks = sorted(
    zip(feedback_data['Name'],
        feedback_data['Feedback'],
        feedback_data['Rating']),
    key=lambda x: x[2],
    reverse=True
)

print("\n----- FEEDBACKS SORTED BY RATING -----")

for name, feedback, rating in sorted_feedbacks:
    print("Name:", name)
    print("Feedback:", feedback)
    print("Rating:", rating)
    print("--------------------")

