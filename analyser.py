import requests
import pandas as pd
import matplotlib.pyplot as plt


def fetch_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Error fetching data. Check username or try again later.")

    return response.json()


def print_repo_summary(repos):
    print("\nRepositories:\n")
    for repo in repos:
       print(f"{repo['name']} - Stars: {repo['stargazers_count']} - Forks: {repo['forks_count']}")


def analyze_repos(repos):
    total_stars = 0
    total_forks = 0

    for repo in repos:
        total_stars += repo["stargazers_count"]
        total_forks += repo["forks_count"]

    return total_stars, total_forks


def build_dataframe(repos):
    repo_data = []

    for repo in repos:
        repo_data.append({
            "name": repo["name"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "language": repo["language"]
        })

    return pd.DataFrame(repo_data)


def plot_language_distribution(df, username):
    language_counts = df["language"].value_counts()

    plt.figure()
    language_counts.plot(kind="bar")
    plt.title(f"Language Distribution for {username}")
    plt.xlabel("Language")
    plt.ylabel("Number of Repositories")
    plt.tight_layout()
    plt.show()


def individual_analysis(username):
    repos = fetch_repos(username)
    print_repo_summary(repos)

    total_stars, total_forks = analyze_repos(repos)
    print("\nSummary:")
    print("Total Stars:", total_stars)
    print("Total Forks:", total_forks)

    df = build_dataframe(repos)
    print("\nDataFrame Preview:")
    print(df.head())

    plot_language_distribution(df, username)


def compare_profiles(user1, user2):
    repos1 = fetch_repos(user1)
    repos2 = fetch_repos(user2)

    stars1, forks1 = analyze_repos(repos1)
    stars2, forks2 = analyze_repos(repos2)

    labels = ["Stars", "Forks"]
    user1_values = [stars1, forks1]
    user2_values = [stars2, forks2]

    x = range(len(labels))

    plt.figure()
    plt.bar(x, user1_values, width=0.4, label=user1)
    plt.bar([i + 0.4 for i in x], user2_values, width=0.4, label=user2)

    plt.xticks([i + 0.2 for i in x], labels)
    plt.ylabel("Count")
    plt.title("GitHub Profile Comparison")
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():
    print("GitHub Profile Analyzer\n")
    print("1. Analyze single profile")
    print("2. Compare two profiles")

    choice = input("\nEnter your choice (1 or 2):\n")

    if choice == "1":
        username = input("\n\nEnter GitHub username: ")
        individual_analysis(username)
    elif choice == "2":
        user1 = input("\n\nEnter first GitHub username: ")
        user2 = input("\n\nEnter second GitHub username: ")
        compare_profiles(user1, user2)
    else:
        print("\nInvalid choice.")


if __name__ == "__main__":
    main()
