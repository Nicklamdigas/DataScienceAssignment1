#RUN ON GOOGLE COLAB
# Data
months = ["07/2019", "08/2019", "09/2019", "10/2019", "11/2019"]
searches = [50, 53, 59, 56, 62]
direct = [39, 47, 42, 51, 51]
social = [70, 80, 90, 87, 92]

# Plot bars
x = range(len(months))
bar_width = 0.25

plt.bar([i - bar_width for i in x], searches, width=bar_width, label="Searches", color="blue")
plt.bar(x, direct, width=bar_width, label="Direct", color="red")
plt.bar([i + bar_width for i in x], social, width=bar_width, label="Social Media", color="orange")

# Labels
plt.xticks(x, months)
plt.ylabel("Visitors (thousands)")
plt.xlabel("Months")
plt.title("Visitors by Web Traffic Sources")
plt.legend()

# Show chart
plt.show()
