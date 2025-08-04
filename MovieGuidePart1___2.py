# The Movie List Program

def display_menu():
  print("The Movie List Program")
  print("-----------------")
  print("COMMAND MENU")
  print("list - List all movies")
  print("add - Add a movie")
  print("del - Delete a movie")
  print("exit - Exit program")


def initialize_movies():
  return ["The Matrix", "Pulp Fiction", "The Shawshank Redemption"]



def display_movies(movie_list):
  print("\nMovie List:")
  for idx, movie in enumerate(movie_list, start=1):
      print(f"{idx}. {movie}")


def add_movie(movie_list):
  title = input("Title: ").strip()
  if title:
      movie_list.append(title)
      print("Movie " + title + " was added.")
  else: 
     print("No title entered.")
     display_movies(movie_list)


def delete_movie(movie_list):
  try:
          number = int(input("Number: "))
          if 1 <= number <= len(movie_list):
              removed = movie_list.pop(number - 1)
              print("Movie " + title + " was deleted.")
          else:
             print("invalid movie number.")
        except ValueError():

          print("Invalid input. Please enter a number.")
    display_movies(movie_list)


def main():
        movies = initialize_movies()

        while True:
          display_heading()
          choice = input("Enter your choice (1-4): ").strip()

          if choice =="1":
              display_movies(movies)          
          elif choice == "2": 
             add_movie(movies) 
          elif choice == "3":
             delete_movie(movies)  
          elif choice == "4":
             print("Exiting Movie Guiude. Goodbye!")

             break
          else:
             print("Invalid selection. Please choose 1-4.") 

    # run the program
    main()