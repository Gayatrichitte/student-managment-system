#include <iostream>
#include <string>
#include <vector>
using namespace std;

class Student
{
private:
    string name;
    char standard;
    char division;
    int rollNo;
    float marks;

public:

    void accept()
    {   cin.ignore();
        cout << "\nEnter Student Name : ";
        getline(cin, name);

        cout << "Enter Standard : ";
        cin >> standard;
        cout << "Enter Division : ";
        cin >> division;
        cout << "Enter Roll Number : ";
        cin >> rollNo;
        cout << "Enter Marks : ";
        cin >> marks;
    }

    void display()
    {
        cout << "\n--------------------------------";
        cout << "\nStudent Details";
        cout << "\n--------------------------------";

        cout << "\nName        : " << name;
        cout << "\nStandard    : " << standard;
        cout << "\nDivision    : " << division;
        cout << "\nRoll Number : " << rollNo;
        cout << "\nMarks       : " << marks << " %";

        cout << "\n--------------------------------\n";
    }
};

int main()
{
    vector<Student> students;
    int choice;

    cout << "=========================================\n";
    cout << "     STUDENT MANAGEMENT SYSTEM\n";
    cout << "=========================================\n";

    do
    {
        cout << "\n========== MENU ==========\n";
        cout << "1. Add Student\n";
        cout << "2. View Students\n";
        cout << "3. Exit\n";
        cout << "==========================\n";

        cout << "Enter Your Choice : ";
        cin >> choice;

        switch(choice)
        {
        case 1:
        {
            Student s;
            s.accept();
            students.push_back(s);

            cout << "\nStudent Added Successfully.\n";
            break;
        }

        case 2:
            if(students.empty())
            {
                cout << "\nNo Student Records Found.\n";
            }
            else
            {
                cout << "\n========== STUDENT RECORDS ==========\n";

                for(int i = 0; i < students.size(); i++)
                {
                    cout << "\nStudent " << i + 1;
                    students[i].display();
                }
            }
            break;

        case 3:
            cout << "\nThank You for Using Student Management System.\n";
            break;

        default:
            cout << "\nInvalid Choice. Please Try Again.\n";
        }
    }while(choice != 3);
    return 0;
}