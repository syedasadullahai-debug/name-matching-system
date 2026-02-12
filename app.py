from names_dataset import NAMES
from matcher import get_best_match_with_threshold, get_ranked_matches


def print_header():
    
    print("      SMART NAME MATCHING SYSTEM")
    


def main():
    print_header()

    while True:
        user_input = input("Enter a name (or type exit): ").strip()

        if user_input.lower() == "exit":
            print("\nExiting system!\n")
            break

        best = get_best_match_with_threshold(user_input, NAMES)
        ranked = get_ranked_matches(user_input, NAMES)

        print("\n Best Match ")
        print(f"Input Name : {best['input']}")

        if best["best_match"] is None:
            print(f"Result     : {best['message']}")
            print(f"Best Score : {best['score']} %")
            print(f"Confidence : {best['confidence']}")
        else:
            print(f"Best Match : {best['best_match']}")
            print(f"Similarity : {best['score']} %")
            print(f"Confidence : {best['confidence']}")

        print("\n Top Similar Names ")

        for i, item in enumerate(ranked, 1):
            print(
                f"{i}. {item['name']} "
                f"({item['score']} %, {item['confidence']})"
            )

        print("\n-------------\n")


if __name__ == "__main__":
    main()
