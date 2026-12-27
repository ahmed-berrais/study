class Document {
    private int number;
    private String title;
    private static int nextNumber = 0;

    public Document(String title) {
        this.number = ++nextNumber;
        this.title = title;
    }

    public int getNumber() {
        return number;
    }

    public String getTitle() {
        return title;
    }

    public String toString() {
        return "Number: " + number + " | Title: " + title;
    }
}

class Book extends Document {
    private String author;
    private int numPages;

    public Book(String title, String author, int numPages) {
        super(title);
        this.author = author;
        this.numPages = numPages;
    }

    public String toString() {
        return "Book - " + super.toString() + " | Author: " + author
                + " | Pages: " + numPages;
    }
}

class Dictionary extends Document {
    private String language;

    public Dictionary(String title, String language) {
        super(title);
        this.language = language;
    }

    public String toString() {
        return "Dictionary - " + super.toString() + " | Language: " + language;
    }
}

class Library {
    Document[] tab;
    int docCount;
    final static int MAX_DOCS = 200;

    public Library() {
        tab = new Document[MAX_DOCS];
        docCount = 0;
    }

    public void addDocument(Document doc) {
        if (docCount < MAX_DOCS) {
            tab[docCount] = doc;
            docCount++;
        } else {
            System.out.println("Addition impossible: library is full.");
        }
    }

    public void displayAll() {
        for (int i = 0; i < docCount; i++) {
            System.out.println(tab[i]);
        }
    }
}

public class TestLibrary {
    public static void main(String[] args) {
        Library lib = new Library();
        lib.addDocument(new Book("Computer Architecture", "Patrick D", 350));
        lib.addDocument(new Book("OOP", "JAIN CL", 284));
        lib.addDocument(new Dictionary("LAROUSSE", "French"));
        lib.displayAll();
    }
}
