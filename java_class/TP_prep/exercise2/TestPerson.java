class Person {
    private String name;
    private int age;

    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public String getName() {
        return name;
    }

    public void display() {
        System.out.println("Name: " + name + " | Age: " + age);
    }
}

class Student extends Person {
    private double[] grades;

    public Student(String name, int age, double[] grades) {
        super(name, age);            // always the first line
        this.grades = grades;
    }

    public double average() {
        double sum = 0;
        for (double g : grades) {
            sum += g;
        }
        return sum / grades.length;
    }

    public void display() {          // override
        super.display();
        System.out.println("Average: " + average());
        if (average() >= 10) {
            System.out.println("Result: Passed");
        } else {
            System.out.println("Result: Failed");
        }
    }
}

class Teacher extends Person {
    private String subject;

    public Teacher(String name, int age, String subject) {
        super(name, age);
        this.subject = subject;
    }

    public String email() {
        return getName().toLowerCase().replace(' ', '.') + "@pristini.tn";
    }

    public void display() {          // override
        super.display();
        System.out.println("Subject: " + subject.toUpperCase());
        System.out.println("Email: " + email());
    }
}

public class TestPerson {
    public static void main(String[] args) {
        double[] grades = {12, 15, 9};
        Student s = new Student("Ali Ben Salah", 20, grades);
        Teacher t = new Teacher("Mona Trabelsi", 40, "Java");

        s.display();
        t.display();
    }
}
