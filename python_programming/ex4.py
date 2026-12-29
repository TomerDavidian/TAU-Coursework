''' Exercise #4. Python for Engineers.'''
#########################################
# Question 1 - do not delete this comment
#########################################
DRINK_SYNONYMS = {
    "coke": ["coke", "coca-cola", "coca cola", "cok", "cola"],
    "lemonade": ["lemonade", "lemnade", "limonade", "lemon soda", "homemade lemonade"],
    "water": ["water", "watr", "watre", "tap water", "bottle water", "mineral water", "mineral", "h2o"],
    "diet coke": ["diet coke", "dietcoke", "light coke", "coke light", "diet cola"],
    "orange juice": ["orange juice", "oj", "oraneg juice", "orangejuice", "fresh oj", "oj100%"],
    "pepsi": ["pepsi", "pepsi-cola", "pepsi cola", "pepsi max", "pepsi maxx"],
    "beer": ["beer", "ale"],
    "sprite": ["sprite", "sprte", "sprit", "7up", "7 up", "lemon soda"],
    "fanta": ["fanta", "fantaa", "fnta", "fanta orange", "orange soda"],
    "apple juice": ["apple juice", "aj", "applejuice", "aple juice", "apple j"],
    "grape juice": ["grape juice", "grapejuice", "grap juice", "grape j"],
    "milk": ["milk", "milc", "whole milk", "skim milk", "almond milk", "soy milk", "oat milk"],
    "club soda": ["club soda", "club-soda", "soda"],
}
SNACK_SYNONYMS = {
    "m&m": ["m&m", "mm", "m and m", "m n m", "mnm", "mnms", "m&ms", "mms"],
    "bamba": ["bamba", "shush", "parpar", "butterfly", "smoki"],
    "cake": ["cake", "cak", "cheesecake", "slice of cake", "cupcake"],
    "skittles": ["skittles"],
    "kitkat": ["kitkat", "kit kat", "kitkat bar", "kit-kit"],
    "mars": ["mars", "mars bar", "marz"],
    "popcorn": ["popcorn", "pop corn", "popped corn"],
    "chocolate": ["chocolate", "choco", "chocolte", "choc", "chocolate bar"],
    "cookies": ["cookies", "cookie", "biscuit", "biscuits", "oreo", "oreos"],
    "chips": ["chips", "crisps", "chip", "potato chips", "crisps pack"],
    "energy bar": ["energy bar", "clif bar", "clif", "power bar"],
}
#############################################
# Do NOT change/update the dictionaries above
#############################################

class Minibar:
    def __init__(self, drinks, snacks):
        self.drinks = drinks
        self.snacks = snacks
        self.bill = 0.0

    def __repr__(self):
            if not self.drinks:
                drinks_str = "No drinks left"
            else:
                drinks_text_list = []
                for name, amount in self.drinks.items():
                    drinks_text_list.append(f"{name} ({amount})")
                drinks_str = "Drinks: " + ", ".join(drinks_text_list)

            if not self.snacks:
                snacks_str = "No snacks left"
            else:
                snacks_text_list = []
                for name, price in self.snacks.items():
                    snacks_text_list.append(f"{name} ({price})")
                snacks_str = "Snacks: " + ", ".join(snacks_text_list)
                
            if self.bill == 0.0:
                bill_str = "No bill yet"
            else:
                bill_str = f"Bill: {self.bill}"
                
            return f"{drinks_str}\n{snacks_str}\n{bill_str}"

    def eat(self, snack):
        snack_lower = snack.lower()
        official_snack_name = None
        for official_name, synonyms_list in SNACK_SYNONYMS.items():
            if snack_lower in synonyms_list:
                official_snack_name = official_name
                break
        if official_snack_name is not None and official_snack_name in self.snacks:
            self.bill += self.snacks[official_snack_name]
            del self.snacks[official_snack_name]
        else:
            print(f"Couldn't find a snack named: {snack_lower}")

    def drink(self, drink):
        drink_lower = drink.lower()
        official_drink_name = None
        
        for official_name, synonyms_list in DRINK_SYNONYMS.items():
            if drink_lower in synonyms_list:
                official_drink_name = official_name
                break
                
        if official_drink_name is not None and official_drink_name in self.drinks:
            self.bill += 13.5
            self.drinks[official_drink_name] -= 1
            if self.drinks[official_drink_name] == 0:
                del self.drinks[official_drink_name]
        else:
            print(f"Couldn't find a drink named: {drink_lower}")

#########################################
# Question 2 - do not delete this comment
#########################################
class Room:
    def __init__(self, minibar, number, guests, clean_level, rank, satisfaction=0.5):
        valid_types = True
        if not isinstance(clean_level, int):
            valid_types = False
        elif not isinstance(rank, int):
            valid_types = False
        elif not isinstance(satisfaction, (int, float)):
            valid_types = False
        elif not isinstance(guests, list):
            valid_types = False
        else:
            for guest in guests:
                if not isinstance(guest, str):
                    valid_types = False
                    break
        if not valid_types:
                    print("Type Error")
                    self.minibar = None
                    self.number = None
                    self.guests = None
                    self.clean_level = None
                    self.rank = None
                    self.satisfaction = None

        else:
            valid_values = True

            if not (0.0 <= satisfaction <= 1.0):
                valid_values = False

            floor = number // 100
            room_in_floor = number % 100

            if not (1 <= floor <= 9):
                valid_values = False
            elif not (1 <= room_in_floor <= 30):
                valid_values = False

            if not valid_values:
                print("Value Error")
                self.minibar = None
                self.number = None
                self.guests = None
                self.clean_level = None
                self.rank = None
                self.satisfaction = None
            else:
                self.minibar = minibar
                self.number = number
                self.clean_level = clean_level
                self.rank = rank
                self.satisfaction = float(satisfaction)
                lowercase_guests = []
                for guest in guests:
                    lowercase_guests.append(guest.lower())
                self.guests = lowercase_guests

    def __repr__(self):
        if self.guests == []:
            guests_str = "empty"
        else:
            sorted_guests = sorted(self.guests)
            guests_str = ", ".join(sorted_guests)
        return (f"Room Number: {self.number}\n"
                f"Guests: {guests_str}\n"
                f"Clean level: {self.clean_level}\n"
                f"Rank: {self.rank}\n"
                f"Satisfaction: {self.satisfaction}\n"
                f"Minibar:\n"
                f"{self.minibar}")

    def is_occupied(self):
        return len(self.guests) > 0

    def clean(self):
        self.clean_level = min(10, self.clean_level + self.rank)

    def better_than(self, other):
        if not self.rank == other.rank:
            return self.rank > other.rank
        elif not self.number // 100 == other.number // 100:
            return self.number // 100 > other.number // 100
        elif not self.clean_level == other.clean_level:
            return self.clean_level > other.clean_level
        
        return False

    def check_in(self, guests):
        if self.is_occupied():
            print("Cannot check-in new guests to an occupied room")
        else:
            lowercase_guests = []
            for guest in guests:
                lowercase_guests.append(guest.lower())
            self.guests = lowercase_guests
            self.satisfaction = 0.5
            self.minibar.bill = 0.0

    def check_out(self):
        if self.is_occupied:
            self.guests = []
        else:
            print("Cannot check-out an empty room")

    def move_to(self, other):
        if not self.is_occupied():
            print("Cannot move guests from an empty room")
        elif other.is_occupied():
            print("Cannot move guests into an occupied room")
        else:
            other.guests = self.guests
            other.minibar.bill = self.minibar.bill
            if other.better_than(self):
                    other.satisfaction = min(1.0, self.satisfaction + 0.1)
            else:
                    other.satisfaction = self.satisfaction
            self.guests = []

#########################################
# Question 3 - do not delete this comment
#########################################
class Hotel:
    def __init__(self, name, rooms):
        self.rooms = rooms
        self.name = name

    def __repr__(self):
        tot_rooms = len(self.rooms)
        occupied_count = 0
        
        for room in self.rooms:
            if room.is_occupied():
                occupied_count += 1

        return f"{self.name} Hotel has: {occupied_count}/{tot_rooms} occupied rooms."

    def check_in(self, guests, rank):
        potential_rooms = []

        for room in self.rooms:
            if not room.is_occupied() and room.rank >= rank:
                potential_rooms.append(room)
        if potential_rooms == []:
            return None
        else:
            best_room = potential_rooms[0]
            for room in potential_rooms:
                if room.better_than(best_room):
                    best_room = room
            best_room.check_in(guests)

            return best_room

    def check_out(self, guest):
        for room in self.rooms:
            if guest.lower() in room.guests:
                room.check_out()
                return room
        return None

    def upgrade(self, guest):
        current_room = None
        for room in self.rooms:
            if guest.lower() in room.guests:
                current_room = room
                break
        if current_room is None:
            return None
        potential_rooms = []
        for room in self.rooms:
            if not room.is_occupied() and room.better_than(current_room):
                potential_rooms.append(room)
        if not potential_rooms:
            return None

        best_room = potential_rooms[0]
        for room in potential_rooms:
            if room.better_than(best_room):
                best_room = room

        current_room.move_to(best_room)

        return best_room

#########################################
# Question 4 - do not delete this comment
#########################################
class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = coeffs

    def __repr__(self):
        if self.coeffs == [0]:
            return "0"
            
        terms = []
        max_degree = len(self.coeffs) - 1
        
        for i in range(len(self.coeffs)):
            coeff = self.coeffs[i]
            current_deg = max_degree - i
            if coeff == 0:
                continue

            if (coeff == 1 or coeff == -1) and current_deg > 0:
                coeff_str = "-" if coeff == -1 else ""
            else:
                coeff_str = str(coeff)
                
            if current_deg == 0:
                x_str = ""
            elif current_deg == 1:
                x_str = "x"
            else:
                x_str = f"x^{current_deg}"
                
            terms.append(coeff_str + x_str)
            
        return " + ".join(terms)

    def __add__(self, other):
        coeffs1 = self.coeffs[::-1]
        coeffs2 = other.coeffs[::-1]
        
        max_len = max(len(coeffs1), len(coeffs2))
        new_coeffs = []
        
        for i in range(max_len):
            val1 = coeffs1[i] if i < len(coeffs1) else 0
            val2 = coeffs2[i] if i < len(coeffs2) else 0
            new_coeffs.append(val1 + val2)
            
        new_poly = Polynomial(new_coeffs[::-1])
        new_poly.verify_zero()
        return new_poly

    def __sub__(self, other):
        coeffs1 = self.coeffs[::-1]
        coeffs2 = other.coeffs[::-1]
        
        max_len = max(len(coeffs1), len(coeffs2))
        new_coeffs = []
        
        for i in range(max_len):
            val1 = coeffs1[i] if i < len(coeffs1) else 0
            val2 = coeffs2[i] if i < len(coeffs2) else 0
            new_coeffs.append(val1 - val2)
            
        new_poly = Polynomial(new_coeffs[::-1])
        new_poly.verify_zero()
        return new_poly

    def __mul__(self, other):
        c1 = self.coeffs[::-1]
        c2 = other.coeffs[::-1]

        res = [0] * (len(c1) + len(c2) - 1)

        for i in range(len(c1)):
            for j in range(len(c2)):
                res[i + j] += c1[i] * c2[j]
        
        new_poly = Polynomial(res[::-1])
        new_poly.verify_zero()
        return new_poly

    def __gt__(self, other):
        if len(self.coeffs) > len(other.coeffs):
            return True
        if len(self.coeffs) < len(other.coeffs):
            return False
            
        for i in range(len(self.coeffs)):
            if self.coeffs[i] > other.coeffs[i]:
                return True
            elif self.coeffs[i] < other.coeffs[i]:
                return False

        return False

    def verify_zero(self):
        while len(self.coeffs) > 1 and self.coeffs[0] == 0:
            self.coeffs.pop(0)

    def calc(self, x):
        return sum(coeff * (x ** i) for i, coeff in enumerate(reversed(self.coeffs)))



if __name__ == '__main__':
    def run_hotel():
        m1 = Minibar({'coke': 10.5, 'lemonade': 1}, {'bamba': 8, 'mars': 12})
        m2 = Minibar({'beer': 10, 'lemonade':4}, {'m&m': 6})
        m3 = Minibar({'orange juice': 3}, {})
        m4 = Minibar({}, {'skittles': 12})
        rooms = [Room(m2, 514, [], 5, 5),
                 Room(m3, 310, ["Ronen", "Shir"], 6, 3),
                 Room(m1, 102, ["Liat"], 7, 1),
                 Room(m4, 223, [], 6, 3)]
        h = Hotel("Dan", rooms)
        test_sep = '\n------------------'
        print('PRINT m1:\n', m1, test_sep, sep="")
        print('PRINT m2:\n', m2, test_sep, sep="")
        print('PRINT h:\n', h, test_sep, sep="")
        liat_room = rooms[2]
        print('CALL: liat_room.eat("bamba")\n', liat_room.minibar.eat("bamba"), test_sep, sep="")
        print('PRINT liat_room.minibar:\n', liat_room.minibar, test_sep, sep="")
        print('CALL: liat_room.drink("lemonade")\n', liat_room.minibar.drink("lemonade"), test_sep, sep="")
        print('PRINT liat_room.minibar:\n', liat_room.minibar, test_sep, sep="")
        print('CALL: h.upgrade("Liat")\n', h.upgrade("Liat"), test_sep, sep="")

        print('CALL: h.check_out("Ronen")\n', h.check_out("Ronen"), test_sep, sep="")
        print('CALL: h.check_out("Ronen")\n', h.check_out("Ronen"), test_sep, sep="")
        print('CALL: h.check_in(["Alice", "Wonder"], 1)\n',
              h.check_in(["Alice", "Wonder"], 1), test_sep, sep="")
        print('CALL: h.check_in(["Alex"], 1)\n', h.check_in(["Alex"], 1), test_sep,
              sep="")
        print('PRINT h:\n', h, test_sep, sep="")
        print('CALL: h.check_in(["Oded", "Shani"], 1)\n',
              h.check_in(["Oded", "Shani"], 1), test_sep, sep="")
        print('CALL: h.check_in(["Oded", "Shani"], 1)\n',
              h.check_in(["Oded", "Shani"], 1), test_sep, sep="")
        print('CALL: h.check_out("Liat")\n', h.check_out("Liat"), test_sep, sep="")
        print('CALL: h.check_out("Liat")\n', h.check_out("Liat"), test_sep, sep="")
        print('PRINT h:\n', h, test_sep, sep="")


    print('==== Q1: Part a Basic tests/output ====')
    drinks1 = {'coke': 3, 'beer': 5, 'water': 10}
    snacks1 = {'m&m': 10.99, 'cake': 40, 'cookies': 23}

    m1 = Minibar(drinks1, snacks1)
    print('1.a', m1.drinks == drinks1 and m1.snacks == snacks1 and m1.bill == 0)
    print('1.a', Minibar({}, {}).snacks == {})

    print('==== Q1: Part b Basic tests/output ====')
    m2 = Minibar({'coke': 3, 'beer': 5, 'water': 10}, {'m&m': 10.5, 'cake': 72.5, 'cookies': 23})
    m2.eat('m&ms')
    print('1.b', 'm&m' not in m2.snacks and m2.bill == 10.5)
    m2.drink('Cola')
    print('1.b', m2.drinks.get('coke') == 2 and m2.bill == 24)

    print('==== Q1: Part c Basic tests/output ====')
    print('1.c', repr(Minibar({}, {})) == 'No drinks left\nNo snacks left\nNo bill yet')
    print('1.c', repr(m2) == 'Drinks: coke (2), beer (5), water (10)\nSnacks: cake (72.5), cookies (23)\nBill: 24.0')


    print('==== Q2: Part b Basic tests/output ====')
    room1 = Room(Minibar({}, {}), 922, [], 9, 2, 1)
    print('2.b', repr(room1) == 'Room Number: 922\nGuests: empty\nClean level: 9\nRank: 2\nSatisfaction: 1.0\nMinibar:\nNo drinks left\nNo snacks left\nNo bill yet')
    room2 = Room(Minibar({}, {}), 923, ['Eyal', 'Rinat', 'Amit'], 2, 2)
    print('2.b', repr(room2) == 'Room Number: 923\nGuests: amit, eyal, rinat\nClean level: 2\nRank: 2\nSatisfaction: 0.5\nMinibar:\nNo drinks left\nNo snacks left\nNo bill yet')

    print('==== Q2: Part c Basic tests/output====')
    print('2.c', not room1.is_occupied())
    print('2.c', room2.is_occupied())

    room1.clean()
    print('2.c', room1.clean_level == 10)
    room2.clean()
    print('2.c', room2.clean_level == 4)

    print('2.c', room1.better_than(room2))

    room1.check_in(['Omer', 'Liav', 'Eden'])
    print('2.c', room1.guests == ['omer', 'liav', 'eden'])
    print('2.c', room1.satisfaction == 0.5)

    room1.check_out()
    print('2.c', room1.guests == [])

    room2.move_to(room1)
    print('2.c', room2.guests == [])
    print('2.c', room1.guests == ['eyal', 'rinat', 'amit'])
    print('2.c', room1.satisfaction == 0.6)

    # Question 3 - compare by yourself to 'run_hotel_output.txt'
    # After you are done implementing all classes and methods, you may call to run_hotel() and
    # compare the results with the file run_hotel_output.txt
    # you should get the same text printed between START and END of Q3 (not including the start and end messages)
    print('==== Q3: run hotel START (not included) ====')
    run_hotel()
    print('==== Q3: run hotel END (not included) ====')



    print('==== Q4: Basic tests/output ====')
    p1 = Polynomial([3, 2, 1])
    p2 = Polynomial([1, 2])
    p3 = Polynomial([2, 0, 6, 0])

    print(1, repr(p1) == '3x^2 + 2x + 1')
    print(2, repr(p2) == 'x + 2')
    print(3, repr(p3) == '2x^3 + 6x')
    print(4, repr(p1 + p2) == '3x^2 + 3x + 3')
    print(5, repr(p1 - p2) == '3x^2 + x + -1')
    print(6, repr(p3 - p3) == '0')
    print(7, repr(p1 * p2) == '3x^3 + 8x^2 + 5x + 2')
    print(8, p1 > p2)
    print(9, (p1 > p3) == False)
    print(10, p1.calc(2) == 17)
    print(11, p2.calc(2) == 4)
    print(12, p3.calc(2) == 28)
