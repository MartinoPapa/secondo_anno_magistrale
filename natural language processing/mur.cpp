#include <iostream>

using namespace std;

string &greet(const string &name)
{
    static string message = "Are";
    message += " " + name;
    return message;
}
int main()
{
    string a = greet("We");
    string b = greet("Mu");
    greet("Rers");
    cout << a << endl;
    cout << b << endl;
    cout << greet("?") << endl;
    return 0;
}
