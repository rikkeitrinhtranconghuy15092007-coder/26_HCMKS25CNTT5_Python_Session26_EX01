# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # SỬA LỖI 1: Gọi hàm khởi tạo của lớp cha để kế thừa các thuộc tính cơ bản
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    # SỬA LỖI 2: Nạp chồng toán tử '>' (Greater Than)
    def __gt__(self, other):
        # Kiểm tra nếu 'other' cũng là một thực thể thuộc lớp Warrior (hoặc con của nó)
        if isinstance(other, Warrior):
            return self.get_total_power() > other.get_total_power()
        return NotImplemented

# --- KỊCH BẢN MATCHMAKING CHUẨN ---
if __name__ == "__main__":
    # Tạo 2 đối tượng chiến binh
    w1 = Warrior("Arthur", 1000, 150, 50)   # Tổng sức mạnh: 150 + 50 = 200
    w2 = Warrior("Lancelot", 900, 180, 10)  # Tổng sức mạnh: 180 + 10 = 190

    # In thông báo xuất trận (Không còn lỗi AttributeError)
    print(f"Chiến binh {w1.name} xuất trận!")

    # So sánh sức mạnh bằng toán tử > (Không còn lỗi TypeError)
    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")