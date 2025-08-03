import json

# Read leaderboard.json
with open('inactive_participants.json', 'r') as f:
    leaderboard = json.load(f)

# Read participants.json
with open('participants.json', 'r') as f:
    participants = json.load(f)

# Convert to sets for efficient intersection
leaderboard_set = set(leaderboard)
participants_set = set(participants)

# Find common elements
common_numbers = leaderboard_set.intersection(participants_set)

print(f"Total numbers in leaderboard.json: {len(leaderboard)}")
print(f"Total numbers in participants.json: {len(participants)}")
print(f"Common numbers: {len(common_numbers)}")
print("\nCommon phone numbers:")
for number in sorted(common_numbers):
    print(number)

# Also find unique to each file
only_in_leaderboard = leaderboard_set - participants_set
only_in_participants = participants_set - leaderboard_set

print(f"\nNumbers only in leaderboard.json: {len(only_in_leaderboard)}")
print(f"Numbers only in participants.json: {len(only_in_participants)}")

