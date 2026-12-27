class Vehicle {
    private static int nextNumber = 0;   // shared by all the vehicles
    protected int number;
    protected String brand;
    protected double pricePerDay;

    public Vehicle(String brand, double pricePerDay) {
        this.number = ++nextNumber;
        this.brand = brand;
        this.pricePerDay = pricePerDay;
    }

    public double rentalPrice(int days) {
        return pricePerDay * days;
    }

    public String toString() {
        return "Number: " + number + " | Brand: " + brand
                + " | Price/day: " + pricePerDay;
    }
}

class Car extends Vehicle {
    private int seats;

    public Car(String brand, double pricePerDay, int seats) {
        super(brand, pricePerDay);
        this.seats = seats;
    }

    public String toString() {
        return super.toString() + " | Seats: " + seats;
    }
}

class Truck extends Vehicle {
    private double insurance;

    public Truck(String brand, double pricePerDay, double insurance) {
        super(brand, pricePerDay);
        this.insurance = insurance;
    }

    public double rentalPrice(int days) {
        return super.rentalPrice(days) + insurance;
    }

    public String toString() {
        return super.toString() + " | Insurance: " + insurance;
    }
}

class Garage {
    private Vehicle[] tab;
    private int count;
    final static int MAX = 3;

    public Garage() {
        tab = new Vehicle[MAX];
        count = 0;
    }

    public void addVehicle(Vehicle v) {
        if (count < MAX) {
            tab[count] = v;
            count++;
        } else {
            System.out.println("Garage is full");
        }
    }

    public void displayAll() {
        for (int i = 0; i < count; i++) {
            System.out.println(tab[i]);
        }
    }

    public double totalPrice(int days) {
        double total = 0;
        for (int i = 0; i < count; i++) {
            total += tab[i].rentalPrice(days);
        }
        return total;
    }
}

public class TestGarage {
    public static void main(String[] args) {
        Garage g = new Garage();
        g.addVehicle(new Car("Kia", 80, 5));
        g.addVehicle(new Truck("Volvo", 200, 50));
        g.addVehicle(new Car("Fiat", 60, 4));
        g.addVehicle(new Car("BMW", 150, 5));

        g.displayAll();
        System.out.println("Total for 2 days: " + g.totalPrice(2));
    }
}
