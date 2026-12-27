class Employee {
    protected int id;
    protected String name;
    protected double baseSalary;

    public Employee(int id, String name, double baseSalary) {
        this.id = id;
        this.name = name;
        this.baseSalary = baseSalary;
    }

    public double calculateSalary() {
        return baseSalary;
    }

    public String toString() {
        return "ID: " + id + " | Name: " + name
                + " | Salary: " + calculateSalary();
    }
}

class Manager extends Employee {
    private double bonus;

    public Manager(int id, String name, double baseSalary, double bonus) {
        super(id, name, baseSalary);
        this.bonus = bonus;
    }

    public double calculateSalary() {
        return super.calculateSalary() + bonus;
    }

    public String toString() {
        return super.toString() + " | Role: Manager (Bonus: " + bonus + ")";
    }
}

class Department {
    Employee[] staff;
    int count;
    final static int MAX_STAFF = 50;

    public Department() {
        staff = new Employee[MAX_STAFF];
        count = 0;
    }

    public void addEmployee(Employee e) {
        if (count < MAX_STAFF) {
            staff[count] = e;
            count++;
        } else {
            System.out.println("Department is full");
        }
    }

    public void displayAll() {
        for (int i = 0; i < count; i++) {
            System.out.println(staff[i]);
        }
    }
}

public class MainCompany {
    public static void main(String[] args) {
        Department d = new Department();
        d.addEmployee(new Employee(1, "Ali", 1500));
        d.addEmployee(new Manager(2, "Sara", 2500, 500));
        d.displayAll();
    }
}
