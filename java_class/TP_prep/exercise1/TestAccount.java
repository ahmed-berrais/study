import java.util.Scanner;

class Account {
    private String owner;
    private double balance;

    public Account(String owner, double balance) {
        this.owner = owner;
        this.balance = balance;
    }

    public Account(String owner) {
        this(owner, 0);              // calls the constructor above
    }

    public String getOwner() {
        return owner;
    }

    public double getBalance() {
        return balance;
    }

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        } else {
            System.out.println("Invalid amount!");
        }
    }

    public void withdraw(double amount) {
        if (amount > 0 && amount <= balance) {
            balance -= amount;
        } else {
            System.out.println("Operation refused!");
        }
    }

    public void display() {
        System.out.println("Owner: " + owner + " | Balance: " + balance + " DT");
    }
}

public class TestAccount {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        Account a1 = new Account("Ali", 100);
        Account a2 = new Account("Sara");
        a1.display();
        a2.display();

        System.out.print("Amount to deposit for Sara: ");
        double amount = sc.nextDouble();
        a2.deposit(amount);
        a2.display();

        a1.withdraw(500);
        a1.withdraw(30);
        a1.display();

        if (a1.getBalance() > a2.getBalance()) {
            System.out.println(a1.getOwner() + " has more money");
        } else if (a1.getBalance() < a2.getBalance()) {
            System.out.println(a2.getOwner() + " has more money");
        } else {
            System.out.println("Same balance");
        }
        sc.close();
    }
}
