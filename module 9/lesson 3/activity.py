import matplotlib.pyplot as plt

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
scores = [88, 92, 85, 90, 95]

plt.plot(days, scores)
plt.show()

plt.plot(days, scores)
plt.title("Scores over the week")
plt.xlabel('Days of the Week')
plt.ylabel('Scores')
plt.grid(True)
plt.ylim(50,100)
plt.show()

plt.plot(days, scores, color='green', marker='o', linestyle='dashed', linewidth=2)
plt.title("Scores over the week")
plt.xlabel('Days of the Week')
plt.ylabel('Scores')
plt.grid(True)
plt.ylim(50,100)
plt.show()

plt.bar(days, scores, color='orange')
plt.title("Scores over the week")
plt.xlabel('Days of the Week')
plt.ylabel('Scores')
plt.show()