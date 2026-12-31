from review.review_manager import ReviewManager


print()
print("========================================")
print("ELIRA AUTHOR REVIEW SYSTEM")
print("========================================")


chapter_number = 5


review = ReviewManager()


summary = review.review_summary(
    chapter_number
)


print()
print(
    f"Chapter: {summary['chapter']}"
)

print(
    "Original available:",
    summary["original_available"]
)

print(
    "Revision available:",
    summary["revision_available"]
)

print(
    "Original characters:",
    summary["original_characters"]
)

print(
    "Revision characters:",
    summary["revision_characters"]
)


# =========================================================
# SHOW OPTIONS
# =========================================================

print()
print("========================================")
print("AUTHOR DECISION")
print("========================================")

print()
print("[1] Keep Original")
print("[2] Accept AI Revision")
print("[3] Reject AI Revision")
print("[4] Save AI Revision as New Draft")

print()


choice = input(
    "Choose an option (1-4): "
).strip()


# =========================================================
# KEEP ORIGINAL
# =========================================================

if choice == "1":

    print()
    print(
        "âœ“ Original manuscript kept."
    )

    print(
        "âœ“ No manuscript changes were made."
    )


# =========================================================
# ACCEPT REVISION
# =========================================================

elif choice == "2":

    print()
    print(
        "âœ“ AI revision selected."
    )

    print(
        "NOTE: The original manuscript is still unchanged."
    )


# =========================================================
# REJECT REVISION
# =========================================================

elif choice == "3":

    print()
    print(
        "âœ“ AI revision rejected."
    )

    print(
        "âœ“ Original manuscript remains unchanged."
    )


# =========================================================
# SAVE AS NEW DRAFT
# =========================================================

elif choice == "4":

    revised = review.load_revised(
        chapter_number
    )

    if not revised:

        print()
        print(
            "âœ— Revised manuscript not found."
        )

    else:

        path = review.save_as_new_draft(
            chapter_number,
            revised
        )

        print()
        print(
            "âœ“ Revision saved as a new draft."
        )

        print(
            "File:",
            path
        )


else:

    print()
    print(
        "âœ— Invalid choice."
    )


print()
print("========================================")
print("REVIEW COMPLETE")
print("========================================")