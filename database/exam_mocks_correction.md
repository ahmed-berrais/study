# Exam mocks: answer key (+ the real DS, corrected)

> ⚠️ Open this **only after** finishing a mock on paper, timed (1h30), without notes.
> Every query below was run on MariaDB with the exact data of the mock, and the result tables are copied from those runs.
> Other answers are often accepted: other column sizes, `JOIN` instead of `INNER JOIN`, `NOT IN` instead of `NOT EXISTS` (unless the question imposes one), another alias. What must match is the **result**.

---

# MOCK EXAM 1: DriveTN (car rental)

## Exercise 1 (8 pts)

**1. (2 pts)** CLIENT already exists, so: BRAND (parent) → CAR → RENTAL (child of both).

```sql
CREATE TABLE brand (
  brand_id   INT PRIMARY KEY,
  brand_name VARCHAR(50) NOT NULL UNIQUE            -- mandatory + never twice
);

CREATE TABLE car (
  car_id     INT PRIMARY KEY,
  model      VARCHAR(50) NOT NULL,
  daily_rate DECIMAL(7,3) NOT NULL CHECK (daily_rate > 0),   -- dinars with millimes → 3 decimals
  car_year   INT CHECK (car_year BETWEEN 2000 AND 2026),
  mileage    INT DEFAULT 0 CHECK (mileage >= 0),
  brand_id   INT NOT NULL,
  FOREIGN KEY (brand_id) REFERENCES brand(brand_id)
);

CREATE TABLE rental (
  rental_id  INT PRIMARY KEY,
  client_id  INT NOT NULL,
  car_id     INT NOT NULL,
  start_date DATE NOT NULL,
  end_date   DATE,                                   -- NULL while the car is still rented
  FOREIGN KEY (client_id) REFERENCES client(client_id),
  FOREIGN KEY (car_id)    REFERENCES car(car_id),
  CHECK (end_date >= start_date)                     -- table-level: uses two columns
);

INSERT INTO brand VALUES (1,'Peugeot'), (2,'Kia'), (3,'Renault'), (4,'Tesla');
```
Grading points: the order of creation, `DECIMAL(7,3)` (or `DECIMAL(6,3)`), `end_date` **without** NOT NULL, the two-column CHECK at table level.
A NULL `end_date` doesn't break the CHECK: a CHECK only refuses a row when the condition is FALSE, and a comparison with NULL is "unknown", not FALSE.

**2. (1 pt)**
```sql
ALTER TABLE car ADD fuel VARCHAR(10) NOT NULL DEFAULT 'Petrol'
    CHECK (fuel IN ('Petrol', 'Diesel', 'Electric'));
```
Tested: inserting `'Gas'` gives `CONSTRAINT car.fuel failed`.

**3. (1 pt)**
```sql
ALTER TABLE client ADD UNIQUE (email);                     -- (a)
ALTER TABLE client CHANGE licence_date licence_since DATE; -- (b) CHANGE old new TYPE
```
`MODIFY email VARCHAR(255) UNIQUE` is also accepted for (a).

**4. (1 pt)**
```sql
REPLACE INTO car VALUES (8, 'Duster', 120, 2025, 0, 3, 'Diesel');
```
car_id 8 already exists, so REPLACE **deletes** the old row and **inserts** the new one: result `8 | Duster | 120.000 | 2025 | 0 | 3 | Diesel`.
With the short version (only car_id, model, daily_rate, brand_id), the columns not given take their **default value or NULL**, because the old row is deleted. Tested: `car_year` became **NULL**, `mileage` **0** (default), `fuel` **'Petrol'** (default, the 'Diesel' was lost).

**5. (0.75 pt)**
```sql
UPDATE car SET daily_rate = daily_rate * 1.05
WHERE brand_id = (SELECT brand_id FROM brand WHERE brand_name = 'Kia');
```
Picanto 70 → 73.500, Sportage 150 → 157.500, Rio 65 → 68.250. (`WHERE brand_id = 2` works but loses points: the question gives the name, not the id.)

**6. (0.75 pt)**
```sql
DELETE FROM rental
WHERE end_date IS NULL
  AND client_id IN (SELECT client_id FROM client WHERE city = 'Sfax');
```
1 row deleted (rental 6, Rami Chaabane). Forgetting `end_date IS NULL` deletes his finished rental too.

**7. (1.5 pts)**
```sql
-- a)
SELECT model, car_year, daily_rate FROM car
WHERE car_year BETWEEN 2020 AND 2024 AND mileage < 50000
ORDER BY car_year DESC, daily_rate ASC;
-- b)
SELECT full_name, city FROM client
WHERE (full_name LIKE '%ss%' AND city = 'Tunis') OR email IS NULL;
-- c)
SELECT * FROM rental WHERE start_date BETWEEN '2026-02-01' AND '2026-02-28';
-- or: WHERE YEAR(start_date) = 2026 AND MONTH(start_date) = 2
```
Results: a) 3008 (2024, 160) · Model 3 (2024, 250) · Sportage (2023, 150) · 208 (2022, 90). Clio is excluded (52000 km).
b) Yassine Jlassi (Tunis) · Amal Hamdi (Sousse) · Nour Ben Ali (Monastir). c) rentals 3 and 4.

## Exercise 2 (8 pts)

**1. (0.5)**
```sql
SELECT c.model, b.brand_name FROM car c INNER JOIN brand b ON c.brand_id = b.brand_id;
```
7 rows: 208 Peugeot, Picanto Kia, Clio Renault, Sportage Kia, 3008 Peugeot, Rio Kia, Model 3 Tesla.

**2. (1)**
```sql
SELECT cl.full_name, c.model, DATEDIFF(r.end_date, r.start_date) AS nb_days
FROM rental r
JOIN client cl ON r.client_id = cl.client_id
JOIN car c     ON r.car_id   = c.car_id
WHERE r.end_date IS NOT NULL
ORDER BY nb_days DESC;
```
| full_name | model | nb_days |
|---|---|---|
| Rami Chaabane | Picanto | 10 |
| Yassine Jlassi | Picanto | 3 |
| Yassine Jlassi | 208 | 3 |
| Salma Ayari | 208 | 3 |
| Yassine Jlassi | Sportage | 2 |
| Amal Hamdi | Clio | 2 |

(The order among equal durations is not guaranteed.) `DATEDIFF(start, end)` gives negative numbers: the later date goes first.

**3. (1)**
```sql
SELECT cl.client_id, cl.full_name, COUNT(r.rental_id) AS nb_rentals
FROM client cl LEFT JOIN rental r ON cl.client_id = r.client_id
GROUP BY cl.client_id, cl.full_name;
```
Yassine 4 · Amal 1 · Rami 2 · Salma 1 · **Nour 0**. With `COUNT(*)` Nour would get 1: wrong.

**4. (1)**
```sql
SELECT b.brand_name, COUNT(c.car_id) AS nb_cars, ROUND(AVG(c.daily_rate), 2) AS avg_rate
FROM brand b JOIN car c ON b.brand_id = c.brand_id
GROUP BY b.brand_id, b.brand_name;
```
Peugeot 2 / 125.00 · Kia 3 / 95.00 · Renault 1 / 75.00 · Tesla 1 / 250.00.

**5. (1)**
```sql
SELECT b.brand_name
FROM brand b JOIN car c ON b.brand_id = c.brand_id
GROUP BY b.brand_id, b.brand_name
HAVING COUNT(c.car_id) >= 2 AND MAX(c.daily_rate) > 100;
```
Peugeot (2 cars, max 160) and Kia (3 cars, max 150). Tesla has max 250 but only 1 car.

**6. (1)**
```sql
SELECT model, daily_rate FROM car
WHERE daily_rate > (SELECT AVG(daily_rate) FROM car);
```
Average = 860 / 7 = 122.857. Result: Sportage 150, 3008 160, Model 3 250.

**7. (1.5)**
```sql
SELECT c.model FROM car c JOIN brand b ON c.brand_id = b.brand_id
WHERE b.brand_name = 'Kia'
UNION
SELECT c.model FROM car c
JOIN rental r  ON c.car_id = r.car_id
JOIN client cl ON r.client_id = cl.client_id
WHERE cl.full_name = 'Yassine Jlassi';
```
By hand: query 1 (Kia) = Picanto, Sportage, Rio. Query 2 (Yassine's rentals 1, 3, 5, 8 → cars 1, 4, 2, 7) = 208, Sportage, Picanto, Model 3.
**UNION → 5 rows**: Picanto, Sportage, Rio, 208, Model 3.
**UNION ALL → 7 rows** (3 + 4): Sportage and Picanto appear twice, because UNION ALL keeps the duplicates.

**8. (1)**
```sql
SELECT c.car_id, c.model FROM car c
WHERE NOT EXISTS (SELECT * FROM rental r WHERE r.car_id = c.car_id);
```
Result: 6, Rio. (NOT IN or LEFT JOIN would give the same rows, but the question imposes NOT EXISTS.)

## Exercise 3 (4 pts)

**1. (1)**
```sql
CREATE VIEW current_rentals AS
SELECT cl.full_name, c.model, r.start_date
FROM rental r
JOIN client cl ON r.client_id = cl.client_id
JOIN car c     ON r.car_id   = c.car_id
WHERE r.end_date IS NULL;

SELECT * FROM current_rentals;
```
Yassine Jlassi, Model 3, 2026-05-20 · Rami Chaabane, 3008, 2026-03-10.

**2. (1)**
```sql
SELECT rental_id, start_date,
       ADDDATE(start_date, INTERVAL 7 DAY) AS expected_return,  -- or ADDDATE(start_date, 7)
       COALESCE(end_date, 'NOT RETURNED')  AS returned_on       -- or IFNULL(end_date, 'NOT RETURNED')
FROM rental;
```
Rental 6 → expected 2026-03-17, NOT RETURNED. Rental 8 → expected 2026-05-27, NOT RETURNED. Rental 1 → 2026-01-12, returned 2026-01-08.

**3. (0.5)**
```sql
SELECT CONCAT(UPPER(b.brand_name), ' - ', c.model) AS car_label
FROM car c JOIN brand b ON c.brand_id = b.brand_id;
```
PEUGEOT - 208, KIA - Picanto, RENAULT - Clio, ...

**4. (1)**
```sql
CREATE PROCEDURE GetCarsInRange(IN minRate DECIMAL(7,3), IN maxRate DECIMAL(7,3))
SELECT model, daily_rate FROM car WHERE daily_rate BETWEEN minRate AND maxRate;

CALL GetCarsInRange(70, 150);
```

**5. (0.5)** 208 (90), Picanto (**70**), Clio (75), Sportage (**150**). Both bounds are included by BETWEEN; Rio (65) and 3008 (160) are out.

---

# MOCK EXAM 2: Dar Pristini (hotel)

## Exercise 1 (8 pts)

**1. (2.5)** Order: ROOM_TYPE → ROOM → GUEST → BOOKING (GUEST can come anywhere before BOOKING).
```sql
CREATE TABLE room_type (
  type_id     INT PRIMARY KEY,
  type_name   VARCHAR(30) NOT NULL UNIQUE,
  price_night DECIMAL(6,2) NOT NULL CHECK (price_night > 0),
  capacity    INT NOT NULL CHECK (capacity BETWEEN 1 AND 6)
);
CREATE TABLE room (
  room_no  INT PRIMARY KEY,
  floor_no INT NOT NULL,
  type_id  INT NOT NULL,
  FOREIGN KEY (type_id) REFERENCES room_type(type_id)
);
CREATE TABLE guest (
  guest_id    INT PRIMARY KEY,
  full_name   VARCHAR(100) NOT NULL,
  country     VARCHAR(50),
  email       VARCHAR(255) UNIQUE,
  referred_by INT,                                        -- NULL = nobody
  FOREIGN KEY (referred_by) REFERENCES guest(guest_id)    -- a table referencing ITSELF
);
CREATE TABLE booking (
  booking_id INT PRIMARY KEY,
  guest_id   INT NOT NULL,
  room_no    INT NOT NULL,
  check_in   DATE NOT NULL,
  check_out  DATE NOT NULL,
  nb_persons INT NOT NULL CHECK (nb_persons >= 1),
  FOREIGN KEY (guest_id) REFERENCES guest(guest_id),
  FOREIGN KEY (room_no)  REFERENCES room(room_no),
  CHECK (check_out > check_in)
);
```

**2. (2)** All tested:

| | Result | Why | Family |
|---|---|---|---|
| a | **rejected** | type 7 doesn't exist in ROOM_TYPE (FK) | referential integrity |
| b | **rejected** | check_out (08-30) is before check_in (09-01): `CHECK (check_out > check_in)` | domain |
| c | **rejected** | rooms 202 and 301 are Suites: can't delete a parent that has children | referential integrity |
| d | **rejected** | 'mehdi@mail.com' already used: UNIQUE | key |
| e | **rejected** | capacity 8 is outside 1..6: CHECK | domain |
| f | **rejected** | room 302 already exists: PRIMARY KEY | key |
| g | **accepted** | Family (type 4) has **no** rooms, so nothing references it | - |

**3. (1.5)**
```sql
ALTER TABLE guest ADD phone VARCHAR(20);                              -- (a)
ALTER TABLE guest MODIFY country VARCHAR(50) NOT NULL DEFAULT 'Tunisia'; -- (b)
ALTER TABLE booking CHANGE nb_persons guests_count INT NOT NULL;      -- (c) keep NOT NULL (and re-add the CHECK if you want it kept)
ALTER TABLE booking RENAME reservation;                               -- (d) or: RENAME TABLE booking TO reservation;
```

**4. (0.75)**
```sql
UPDATE room_type SET price_night = price_night * 1.08
WHERE type_id IN (SELECT type_id FROM room WHERE floor_no = 3);
```
Floor 3 = rooms 301 (Suite) and 302 (Single) → Single 80 → 86.40, Suite 250 → 270.00. `IN`, not `=`: the subquery returns 2 rows.

**5. (1.25)**
```sql
CREATE TABLE vip_guest (
  guest_id  INT PRIMARY KEY,
  full_name VARCHAR(100)
);
INSERT INTO vip_guest
SELECT g.guest_id, g.full_name FROM guest g
WHERE g.guest_id IN (SELECT guest_id FROM booking GROUP BY guest_id HAVING COUNT(*) > 1);
```
Result: 1 Mehdi Karoui (3 bookings), 2 Claire Martin (2 bookings). No `VALUES` with INSERT ... SELECT.

## Exercise 2 (8 pts)

**1. (1.5)**
```sql
SELECT g.full_name, b.room_no, t.type_name,
       DATEDIFF(b.check_out, b.check_in) AS nights,
       DATEDIFF(b.check_out, b.check_in) * t.price_night AS cost
FROM booking b
JOIN guest g     ON b.guest_id = g.guest_id
JOIN room r      ON b.room_no  = r.room_no
JOIN room_type t ON r.type_id  = t.type_id      -- 4 tables: the price is in ROOM_TYPE, reached via ROOM
ORDER BY cost DESC;
```
| full_name | room_no | type_name | nights | cost |
|---|---|---|---|---|
| Mehdi Karoui | 301 | Suite | 7 | 1750.00 |
| Claire Martin | 202 | Suite | 5 | 1250.00 |
| Mehdi Karoui | 202 | Suite | 4 | 1000.00 |
| Claire Martin | 102 | Double | 3 | 360.00 |
| Marco Rossi | 201 | Double | 2 | 240.00 |
| Leila Saidi | 101 | Single | 2 | 160.00 |
| Hans Muller | 103 | Double | 1 | 120.00 |
| Mehdi Karoui | 101 | Single | 1 | 80.00 |

**2. (1)** Self join, LEFT so that Mehdi and Sonia stay.
```sql
SELECT g.full_name AS guest, p.full_name AS referred_by
FROM guest g LEFT JOIN guest p ON g.referred_by = p.guest_id;
```
Mehdi → NULL · Claire → Mehdi · Leila → Mehdi · Marco → Claire · Sonia → NULL · Hans → Leila.

**3. (0.75)**
```sql
SELECT t.type_name, COUNT(r.room_no) AS nb_rooms
FROM room_type t LEFT JOIN room r ON t.type_id = r.type_id
GROUP BY t.type_id, t.type_name;
```
Single 2 · Double 3 · Suite 2 · **Family 0**.

**4. (1)**
```sql
SELECT t.type_name, SUM(DATEDIFF(b.check_out, b.check_in) * t.price_night) AS revenue
FROM booking b
JOIN room r      ON b.room_no = r.room_no
JOIN room_type t ON r.type_id = t.type_id
GROUP BY t.type_id, t.type_name
HAVING revenue > 1000            -- MySQL accepts the alias; SUM(...) > 1000 is safer on paper
ORDER BY revenue DESC;
```
Only **Suite, 4000.00** (1750 + 1250 + 1000). Double = 720, Single = 240.

**5. (0.75)**
```sql
SELECT booking_id, DATEDIFF(check_out, check_in) AS nights
FROM booking
WHERE DATEDIFF(check_out, check_in) > (SELECT AVG(DATEDIFF(check_out, check_in)) FROM booking);
```
Average = 25 / 8 = 3.125 → bookings 1 (4 nights), 4 (7), 6 (5). Booking 2 (3 nights) is **not** above 3.125.

**6. (1)**
```sql
SELECT type_name, price_night FROM room_type
WHERE price_night > ALL (SELECT price_night FROM room_type WHERE capacity <= 2);
```
The list = Single 80, Double 120. **> ALL** = greater than the max (120) → **Suite 250, Family 180**.
With **> ANY** = greater than the min (80) → **Double 120, Suite 250, Family 180** (Single is not > 80).

**7. (0.75)**
```sql
SELECT MIN(avg_price) AS min_avg, MAX(avg_price) AS max_avg
FROM (SELECT r.floor_no, AVG(t.price_night) AS avg_price
      FROM room r JOIN room_type t ON r.type_id = t.type_id
      GROUP BY r.floor_no) AS floor_avg;          -- the alias is mandatory
```
Per floor: 1 → (80+120+120)/3 = 106.67 · 2 → (120+250)/2 = 185 · 3 → (250+80)/2 = 165. Result: **106.67 and 185.00**.

**8. (0.5)**
```sql
SELECT g.full_name FROM guest g
WHERE EXISTS (SELECT * FROM booking b
              JOIN room r      ON b.room_no = r.room_no
              JOIN room_type t ON r.type_id = t.type_id
              WHERE b.guest_id = g.guest_id AND t.type_name = 'Suite');
```
Mehdi Karoui, Claire Martin.

**9. (0.75)** Run it by hand in execution order:
1. FROM + LEFT JOIN: every guest with each booking; Sonia gets one row with NULLs.
2. WHERE removes Hans (Germany).
3. GROUP BY country: Tunisia = Mehdi ×3 + Leila ×1 + Sonia (NULL row) · France = Claire ×2 · Italy = Marco ×1.
4. COUNT(b.booking_id): Tunisia 4, France 2, Italy 1. HAVING >= 2 removes Italy.

| country | nb |
|---|---|
| France | 2 |
| Tunisia | 4 |

With `COUNT(*)`: Sonia's NULL row is counted → **Tunisia 5**, France still 2, Italy still excluded (1).

## Exercise 3 (4 pts)

**1. (1.25)**
```sql
CREATE VIEW guest_stats AS
SELECT g.guest_id, g.full_name,
       COUNT(b.booking_id) AS nb_bookings,
       SUM(DATEDIFF(b.check_out, b.check_in)) AS total_nights
FROM guest g JOIN booking b ON g.guest_id = b.guest_id
GROUP BY g.guest_id, g.full_name;

SELECT * FROM guest_stats WHERE total_nights > 5;
```
Mehdi Karoui: 3 bookings, 12 nights · Claire Martin: 2 bookings, 8 nights.
**No**, `nb_bookings` can't be updated: it's computed with COUNT and GROUP BY, it isn't stored in any base table. Tested: `The target table guest_stats of the UPDATE is not updatable`.

**2. (0.5)**
```sql
RENAME TABLE guest_stats TO loyalty_view;
DROP VIEW loyalty_view;
```
Nothing happens to GUEST and BOOKING: a view stores no data, dropping it only removes the saved SELECT.

**3. (0.75)**
```sql
SELECT UPPER(g.full_name) AS guest,
       DAYNAME(b.check_in) AS arrival_day,          -- or DATE_FORMAT(b.check_in, '%W')
       COALESCE(g.email, 'no email') AS contact     -- or IFNULL(g.email, 'no email')
FROM booking b JOIN guest g ON b.guest_id = g.guest_id;
```
First rows: MEHDI KAROUI, Monday, mehdi@mail.com · CLAIRE MARTIN, Wednesday, no email · ...

**4. (0.5)**
```sql
SELECT b.booking_id,
       CEIL(DATEDIFF(b.check_out, b.check_in) * t.price_night / b.nb_persons)      AS per_person_up,
       FORMAT(DATEDIFF(b.check_out, b.check_in) * t.price_night / b.nb_persons, 2) AS per_person
FROM booking b
JOIN room r      ON b.room_no = r.room_no
JOIN room_type t ON r.type_id = t.type_id
WHERE t.type_name = 'Suite';
```
Booking 1: 1000/2 = 500 → 500 / '500.00' · Booking 4: 1750/3 = 583.33 → **584** / '583.33' · Booking 6: 1250/4 = 312.5 → **313** / '312.50'.

**5. (1)**
```sql
CREATE PROCEDURE GetBookingsByCountry(IN p_country VARCHAR(50))
SELECT g.full_name, b.booking_id, b.check_in
FROM booking b JOIN guest g ON b.guest_id = g.guest_id
WHERE g.country = p_country;

CALL GetBookingsByCountry('Tunisia');
```
**4 rows**: Mehdi (1, 4, 8) and Leila (3). Sonia is Tunisian but has no booking (INNER JOIN).

---

# THE REAL DS (Pristini Library), corrected

Tested on the exact DS data. Only the answers; the methods are the same as above.

## Exercise 1

**1.** The statement asks for CATEGORY, BOOK and LOAN, but LOAN references MEMBER, so MEMBER must exist first (create it, or write that it is assumed to exist). The list of constraints is missing from the statement, so put the sensible ones.
```sql
CREATE DATABASE pristini_library;
USE pristini_library;
CREATE TABLE category (cat_id INT PRIMARY KEY, cat_name VARCHAR(50) NOT NULL UNIQUE);
CREATE TABLE member (member_id INT PRIMARY KEY, full_name VARCHAR(100) NOT NULL,
  email VARCHAR(255) UNIQUE, city VARCHAR(50), join_date DATE);
CREATE TABLE book (
  book_id INT PRIMARY KEY, title VARCHAR(150) NOT NULL,
  price DECIMAL(6,2) NOT NULL CHECK (price > 0), publish_year INT,
  stock INT DEFAULT 0 CHECK (stock >= 0), cat_id INT,
  FOREIGN KEY (cat_id) REFERENCES category(cat_id));
CREATE TABLE loan (
  loan_id INT PRIMARY KEY, member_id INT NOT NULL, book_id INT NOT NULL,
  loan_date DATE NOT NULL, return_date DATE,
  FOREIGN KEY (member_id) REFERENCES member(member_id),
  FOREIGN KEY (book_id) REFERENCES book(book_id),
  CHECK (return_date >= loan_date));
INSERT INTO category VALUES (1,'Science'), (2,'Literature'), (3,'Informatics');
```
**2.** `ALTER TABLE member ADD phone VARCHAR(15) UNIQUE;`

**3.** The member has 6 values because Q2 added `phone`:
```sql
INSERT INTO book VALUES (7, 'Modern Databases', 48.5, 2024, 10, 3);
INSERT INTO member VALUES (5, 'Sami Gharbi', 'sami@email.com', 'Sousse', '2026-09-15', '20123456');
```
**4.**
```sql
UPDATE book SET price = price * 1.10
WHERE cat_id = (SELECT cat_id FROM category WHERE cat_name = 'Science');
```
**5.** `DELETE FROM loan WHERE return_date < '2024-01-01';` (0 rows on the given data: all loans are from 2026.)

**6.**
```sql
SELECT title, price FROM book
WHERE publish_year BETWEEN 2020 AND 2025 AND price > 30 ORDER BY price DESC;   -- a
SELECT full_name, email FROM member WHERE full_name LIKE 'K%' OR city = 'Tunis'; -- b
SELECT * FROM loan WHERE return_date IS NULL;                                  -- c
```

## Exercise 2
```sql
-- 1
SELECT b.title, c.cat_name FROM book b JOIN category c ON b.cat_id = c.cat_id;
-- 2
SELECT m.full_name, b.title, l.loan_date
FROM member m JOIN loan l ON m.member_id = l.member_id
JOIN book b ON l.book_id = b.book_id
ORDER BY l.loan_date;
-- 3  (Omar → 0, only with COUNT(l.loan_id))
SELECT m.member_id, m.full_name, COUNT(l.loan_id) AS nb_loans
FROM member m LEFT JOIN loan l ON m.member_id = l.member_id
GROUP BY m.member_id, m.full_name;
-- 4
SELECT c.cat_name, COUNT(b.book_id) AS nb_books, AVG(b.price) AS avg_price
FROM category c JOIN book b ON c.cat_id = b.cat_id
GROUP BY c.cat_id, c.cat_name;
-- 5
SELECT c.cat_name FROM category c JOIN book b ON c.cat_id = b.cat_id
GROUP BY c.cat_id, c.cat_name
HAVING AVG(b.price) > 40 AND COUNT(b.book_id) >= 2;
-- 6
SELECT m.full_name FROM member m JOIN loan l ON m.member_id = l.member_id
GROUP BY m.member_id, m.full_name HAVING COUNT(l.loan_id) > 2;
-- 7
SELECT full_name FROM member WHERE city = 'Tunis'
UNION
SELECT full_name FROM member WHERE join_date > '2025-01-01';
-- 9
SELECT book_id, title FROM book WHERE book_id NOT IN (SELECT book_id FROM loan);
```
Results (tested):
- Q3: Ines 3 · Kalthoum 1 · Hana 2 · **Omar 0** (`COUNT(*)` gives Omar 1: wrong).
- Q4: Science 2 books, 41.50 · Literature 2, 21.75 · Informatics 2, 56.00.
- Q5: **Science** (41.5 > 40) and **Informatics** (56). Literature fails.
- Q6: **Ines Baccouche** only (3 loans; Hana has 2, and 2 is not > 2).
- **Q8**: Tunis → Ines, Hana. Joined after 2025-01-01 → Hana (2025-03-05), Omar (2026-01-20). **UNION = 3 rows: Ines Baccouche, Hana Mejdi, Omar Trabelsi.** With **UNION ALL = 4 rows**: Hana Mejdi appears twice, because UNION ALL doesn't remove duplicates.
- Q9: **5 Chemistry Today** and **6 Les Misérables** (borrowed books are 1, 2, 3, 4).
