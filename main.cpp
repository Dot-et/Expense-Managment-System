#include <iostream>
#include <fstream>
#include <limits>
using namespace std;

//////////////////////////////////////
// EXPENSE STRUCTURE (LINKED LIST)
//////////////////////////////////////

struct Expense {
    int id;
    string date;
    string category;
    double amount;
    string description;
    Expense* next;
};

Expense* head = NULL;

//////////////////////////////////////
// STACK (UNDO DELETE)
//////////////////////////////////////

struct StackNode {
    Expense data;
    StackNode* next;
};

StackNode* top = NULL;

void pushStack(Expense e) {
    StackNode* newNode = new StackNode;
    newNode->data = e;
    newNode->next = top;
    top = newNode;
}

void undoDelete() {
    if (!top) {
        cout << "Nothing to undo.\n";
        return;
    }

    Expense* newNode = new Expense;
    *newNode = top->data;
    newNode->next = head;
    head = newNode;

    StackNode* temp = top;
    top = top->next;
    delete temp;

    cout << "Undo successful!\n";
}

//////////////////////////////////////
// GRAPH (USER RELATIONSHIPS)
//////////////////////////////////////
const int MAX_USERS = 10;

string users[MAX_USERS];
int graph[MAX_USERS][MAX_USERS] = {0};
int userCount = 0;

void addUser() {
    if (userCount >= MAX_USERS) {
        cout << "Max users reached!\n";
        return;
    }

    // safer input buffer clearing
    cin.ignore(numeric_limits<streamsize>::max(), '\n');

    cout << "Enter User Name: ";
    getline(cin, users[userCount]);

    if (users[userCount].empty()) {
        cout << "Invalid name! Try again.\n";
        return;
    }

    userCount++;
    cout << "User Added!\n";
}
void addConnection() {
    int u, v;

    cout << "Enter User 1 index: ";
    cin >> u;
    cout << "Enter User 2 index: ";
    cin >> v;

    if (u >= userCount || v >= userCount) {
        cout << "Invalid index!\n";
        return;
    }

    graph[u][v] = 1;
    graph[v][u] = 1;

    cout << "Connection Added!\n";
}

void displayGraph() {
    cout << "\n===== USER GRAPH =====\n";

    for (int i = 0; i < userCount; i++) {
        cout << users[i] << " -> ";

        for (int j = 0; j < userCount; j++) {
            if (graph[i][j] == 1)
                cout << users[j] << " ";
        }

        cout << endl;
    }
}

//////////////////////////////////////
// ADD EXPENSE
//////////////////////////////////////

void addExpense() {
    Expense* newNode = new Expense;

    cout << "Enter ID: ";
    cin >> newNode->id;
    cin.ignore();

    cout << "Enter Date: ";
    getline(cin, newNode->date);

    cout << "Enter Category: ";
    getline(cin, newNode->category);

    cout << "Enter Amount: ";
    cin >> newNode->amount;
    cin.ignore();

    cout << "Enter Description: ";
    getline(cin, newNode->description);

    newNode->next = NULL;

    if (!head)
        head = newNode;
    else {
        Expense* temp = head;
        while (temp->next)
            temp = temp->next;
        temp->next = newNode;
    }

    cout << "Expense Added!\n";
}

//////////////////////////////////////
// DISPLAY EXPENSES
//////////////////////////////////////

void displayExpenses() {
    if (!head) {
        cout << "No expenses.\n";
        return;
    }

    Expense* temp = head;

    while (temp) {
        cout << "\nID: " << temp->id;
        cout << "\nDate: " << temp->date;
        cout << "\nCategory: " << temp->category;
        cout << "\nAmount: " << temp->amount;
        cout << "\nDescription: " << temp->description;
        cout << "\n----------------------";
        temp = temp->next;
    }
}

//////////////////////////////////////
// SEARCH
//////////////////////////////////////

void searchExpense() {
    int id;
    cout << "Enter ID: ";
    cin >> id;

    Expense* temp = head;

    while (temp) {
        if (temp->id == id) {
            cout << "Found:\n";
            cout << temp->category << " - " << temp->amount << endl;
            return;
        }
        temp = temp->next;
    }

    cout << "Not found.\n";
}

//////////////////////////////////////
// DELETE
//////////////////////////////////////

void deleteExpense() {
    int id;
    cout << "Enter ID: ";
    cin >> id;

    Expense* temp = head;
    Expense* prev = NULL;

    while (temp && temp->id != id) {
        prev = temp;
        temp = temp->next;
    }

    if (!temp) {
        cout << "Not found.\n";
        return;
    }

    pushStack(*temp);

    if (!prev)
        head = temp->next;
    else
        prev->next = temp->next;

    delete temp;

    cout << "Deleted!\n";
}

//////////////////////////////////////
// UPDATE
//////////////////////////////////////

void updateExpense() {
    int id;
    cout << "Enter ID: ";
    cin >> id;
    cin.ignore();

    Expense* temp = head;

    while (temp) {
        if (temp->id == id) {
            cout << "New Date: ";
            getline(cin, temp->date);

            cout << "New Category: ";
            getline(cin, temp->category);

            cout << "New Amount: ";
            cin >> temp->amount;
            cin.ignore();

            cout << "New Description: ";
            getline(cin, temp->description);

            cout << "Updated!\n";
            return;
        }
        temp = temp->next;
    }

    cout << "Not found.\n";
}

//////////////////////////////////////
// TOTAL
//////////////////////////////////////

void totalExpense() {
    double total = 0;

    Expense* temp = head;

    while (temp) {
        total += temp->amount;
        temp = temp->next;
    }

    cout << "Total Expense = " << total << endl;
}

//////////////////////////////////////
// FILE SAVE
//////////////////////////////////////

void saveToFile() {
    ofstream file("expenses.txt");

    Expense* temp = head;

    while (temp) {
        file << temp->id << "\n"
             << temp->date << "\n"
             << temp->category << "\n"
             << temp->amount << "\n"
             << temp->description << "\n";

        temp = temp->next;
    }

    file.close();
}

//////////////////////////////////////
// FILE LOAD
//////////////////////////////////////

void loadFromFile() {
    ifstream file("expenses.txt");

    if (!file) return;

    while (true) {
        Expense* newNode = new Expense;

        if (!(file >> newNode->id)) {
            delete newNode;
            break;
        }

        file.ignore();

        getline(file, newNode->date);
        getline(file, newNode->category);

        file >> newNode->amount;
        file.ignore();

        getline(file, newNode->description);

        newNode->next = NULL;

        if (!head)
            head = newNode;
        else {
            Expense* temp = head;
            while (temp->next)
                temp = temp->next;
            temp->next = newNode;
        }
    }

    file.close();
}

//////////////////////////////////////
// MAIN MENU
//////////////////////////////////////

int main() {
    loadFromFile();

    int choice;

    do {
        cout << "\n===== EXPENSE SYSTEM =====\n";
        cout << "1.Add Expense\n";
        cout << "2.View Expenses\n";
        cout << "3.Search Expense\n";
        cout << "4.Delete Expense\n";
        cout << "5.Update Expense\n";
        cout << "6.Total Expense\n";
        cout << "7.Undo Delete\n";
        cout << "8.Add User\n";
        cout << "9.Add Connection\n";
        cout << "10.Show Graph\n";
        cout << "11.Save & Exit\n";

        cout << "Choice: ";
        cin >> choice;

        switch (choice) {
            case 1: addExpense(); break;
            case 2: displayExpenses(); break;
            case 3: searchExpense(); break;
            case 4: deleteExpense(); break;
            case 5: updateExpense(); break;
            case 6: totalExpense(); break;
            case 7: undoDelete(); break;
            case 8: addUser(); break;
            case 9: addConnection(); break;
            case 10: displayGraph(); break;
            case 11: saveToFile(); cout << "Saved!\n"; break;
            default: cout << "Invalid!\n";
        }

    } while (choice != 11);

    return 0;
}