class Shape {
    private double x;
    private double y;

    public Shape() {
        this(0, 0);
    }

    public Shape(double x, double y) {
        this.x = x;
        this.y = y;
    }

    public String toString() {
        return "Position : (" + x + "," + y + ")";
    }
}

class Circle extends Shape {
    final static double PI = 3.141592564;   // the value her output uses
    private double radius;

    public Circle() {
        super();
        radius = 0;
    }

    public Circle(double x, double y, double radius) {
        super(x, y);
        this.radius = radius;
    }

    public void setRadius(double radius) {
        this.radius = radius;
    }

    public double surfaceCalc() {
        return PI * radius * radius;
    }

    public boolean isBigger1(Circle c) {
        return this.surfaceCalc() > c.surfaceCalc();
    }

    public static boolean isBigger2(Circle c1, Circle c2) {
        return c1.surfaceCalc() > c2.surfaceCalc();
    }

    public String toString() {
        return super.toString() + " Radius : " + radius
                + " Surface : " + surfaceCalc();
    }
}

class Cylinder extends Circle {
    private double h;

    public Cylinder(double x, double y, double radius, double h) {
        super(x, y, radius);
        this.h = h;
    }

    public double volumeCalc() {
        return surfaceCalc() * h;
    }

    public String toString() {
        return super.toString() + " Height : " + h
                + "\n  Volume : " + volumeCalc();
    }
}

public class MainShape {
    public static void main(String[] args) {
        Circle c1 = new Circle(1, 1, 3);
        Circle c2 = new Circle();
        System.out.println("Circle c1: " + c1);
        System.out.println("Circle c2: " + c2);

        if (c1.isBigger1(c2)) {              // or: Circle.isBigger2(c1, c2)
            System.out.println("c1 is bigger than c2");
        } else {
            System.out.println("c1 is not bigger than c2");
        }

        c2.setRadius(4);
        System.out.println(c1);
        System.out.println(c2);

        Cylinder c3 = new Cylinder(1, 1, 5, 3);
        System.out.println("Cylinder c3: " + c3);
    }
}
