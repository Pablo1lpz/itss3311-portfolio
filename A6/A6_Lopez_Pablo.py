# ITSS 3311
# Assignment 6: Hero Builder Toolkit - Part 2
# Student Name: Pablo Lopez
# Date: October 11, 2026
# File: hero_builder_part2.py
#
# Description:
# updated hero toolkit script that uses regex fullmatch to filter out garbage input,
# saves and loads hero stats using file i/o, and keeps the original a5 functions working
# AI Assistance: used AI hints to set up re.fullmatch patterns and fix file reading logic

import os
import random
import re


# -------------------------------------------------------------------
# A5 Functions (kept intact from previous assignment)
# -------------------------------------------------------------------
def create_hero(name, role="Warrior"):
    """Formats and returns the hero's name and role."""
    return f"{name} the {role}"


def roll_damage(weapon, bonus=0):
    """Calculates random base damage + bonus and returns total and narrative."""
    base = random.randint(1, 10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"


def level_up(current_level, xp_earned=50):
    """Determines if the hero has enough XP to level up."""
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    return current_level


# -------------------------------------------------------------------
# Input Validation (using re.fullmatch so bad inputs get rejected)
# -------------------------------------------------------------------
def get_valid_name():
    # regex pattern r"[A-Za-z ]+" forces input to contain only uppercase/lowercase letters and spaces
    while True:
        name = input("Enter hero name: ").strip()
        if re.fullmatch(r"[A-Za-z ]+", name):
            return name
        print("Invalid name -- letters and spaces only. Try again.")


def get_valid_hero_id():
    # regex pattern r"[A-Za-z]{3}\d{3}" requires exactly 3 letters followed by 3 digits
    while True:
        hero_id = input(
            "Enter hero ID (3 letters + 3 digits, e.g. ZAR123): "
        ).strip()
        if re.fullmatch(r"[A-Za-z]{3}\d{3}", hero_id):
            return hero_id.upper()
        print(
            "Invalid Hero ID -- must be 3 letters followed by 3 numbers. Try again."
        )


def get_valid_email():
    # regex pattern requires non-empty domain labels separated by single dots (prevents consecutive dots like ..)
    while True:
        email = input("Enter guild email: ").strip()
        if re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}",
            email,
        ):
            return email
        print("Invalid email format. Try again.")


# -------------------------------------------------------------------
# File I/O Functions (Saving and Loading)
# -------------------------------------------------------------------
def load_hero_from_file():
    """Checks for saved_hero.txt on startup and offers to load the hero data."""
    filename = "saved_hero.txt"

    # os.path.exists checks if save file is present so the script doesn't crash on the first run
    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                lines = [line.strip() for line in file.readlines()]
                if len(lines) >= 4:
                    name, role, hero_id, email = (
                        lines[0],
                        lines[1],
                        lines[2],
                        lines[3],
                    )

                    load_choice = (
                        input(f"Saved hero found. Load {name}? (Y/N): ")
                        .strip()
                        .lower()
                    )
                    if load_choice == "y":
                        print(
                            f"\nWelcome back, {name} the {role}! (ID: {hero_id}, Email: {email})\n"
                        )
                        return create_hero(name, role)
        except Exception as e:
            print(f"Error reading save file: {e}")
    else:
        print("No saved hero found. Let's create one!")

    return None


def save_hero_to_file(name, role, hero_id, email):
    """Saves hero attributes to saved_hero.txt using open() in write mode."""
    try:
        # file lines are saved in specific sequence (name, role, id, email) so reading them back matches order
        with open("saved_hero.txt", "w") as file:
            file.write(f"{name}\n")
            file.write(f"{role}\n")
            file.write(f"{hero_id}\n")
            file.write(f"{email}\n")
        print("Hero saved!")
    except Exception as e:
        print(f"Error saving hero file: {e}")


# -------------------------------------------------------------------
# Main Menu Program
# -------------------------------------------------------------------
def main():
    # Check for existing hero at startup
    hero = load_hero_from_file()

    playing = True
    while playing:
        print("\n1) Create a Hero")
        print("2) Roll for Damage")
        print("3) Level Up")
        print("Q) Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = get_valid_name()
            hero_id = get_valid_hero_id()
            email = get_valid_email()

            use_default = (
                input("Use default role (Warrior)? (Y/N): ").strip().lower()
            )
            if use_default == "y":
                role = "Warrior"
            else:
                role = input("Enter role: ").strip()

            hero = create_hero(name, role)
            save_hero_to_file(name, role, hero_id, email)
            print(f"{hero} has entered the realm!")

        elif choice == "2":
            weapon = input("Enter weapon: ").strip()
            use_default = (
                input("Use default bonus (0)? (Y/N): ").strip().lower()
            )
            if use_default == "y":
                total, message = roll_damage(weapon)
            else:
                try:
                    bonus = int(input("Enter bonus: "))
                    total, message = roll_damage(weapon, bonus)
                except ValueError:
                    print("Invalid bonus entry. Using default bonus of 0.")
                    total, message = roll_damage(weapon)
            print(message)

        elif choice == "3":
            try:
                current_level = int(input("Enter current level: "))
                use_default = (
                    input("Use default XP gain (50)? (Y/N): ").strip().lower()
                )

                if use_default == "y":
                    new_level = level_up(current_level)
                else:
                    xp_earned = int(input("Enter XP earned: "))
                    new_level = level_up(current_level, xp_earned)

                if new_level > current_level:
                    print(f"Leveled up! Your level is now {new_level}.")
                else:
                    print(
                        f"Not enough XP to level up. Still level {new_level}."
                    )
            except ValueError:
                print("Invalid numerical input for level or XP.")

        elif choice.upper() == "Q":
            print("Farewell, adventurer!")
            playing = False
        else:
            print("Invalid choice, please select 1, 2, 3, or Q.")


if __name__ == "__main__":
    main()