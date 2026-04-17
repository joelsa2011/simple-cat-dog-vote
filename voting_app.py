# ... existing code ...

import sqlite3

class VotingApp:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS votes (
                id INTEGER PRIMARY KEY,
                vote TEXT
            )
        ''')
        self.conn.commit()

    def cast_vote(self, vote):
        self.cursor.execute('INSERT INTO votes (vote) VALUES (?)', (vote,))
        self.conn.commit()

    def get_votes(self):
        self.cursor.execute('SELECT * FROM votes')
        return self.cursor.fetchall()

def main():
    app = VotingApp('votes.db')

    while True:
        print('\nVoting App')
        print('-----------')
        print('1. Cast a vote')
        print('2. View all votes')
        print('3. Quit')

        choice = input('Choose an option: ')

        if choice == '1':
            vote = input('Do you love cats or dogs? ')
            app.cast_vote(vote)
        elif choice == '2':
            votes = app.get_votes()
            for i, (id, vote) in enumerate(votes):
                print(f'Vote {i+1}: {vote}')
        elif choice == '3':
            break
        else:
            print('Invalid option. Please choose again.')

if __name__ == '__main__':
    main()

# ... existing code ...
