from config.database import get_connection


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    print("Database connected.")

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()