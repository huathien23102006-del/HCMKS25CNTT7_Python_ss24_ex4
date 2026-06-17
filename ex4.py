"""
    (1) Class Design Document
    Class: MenuItem
    1. Class Attributes
    service_charge
    Thuộc tính dùng chung cho toàn bộ món.
    Ví dụ:
    0.0

    Ngày lễ:

    0.1

    Tất cả món tự động tăng giá bán.

    2. Instance Attributes
    Public:
    item_id
    item_name

    Có thể truy cập:

    item.item_name
    Private:
    __base_price
    __is_available

    Dùng Name Mangling để bảo vệ:

    Giá gốc
    Trạng thái bán

    Không cho phép:

    item.base_price = -50000
    3. Methods
    __init__()

    Khởi tạo:

    item_id
    item_name
    __base_price
    __is_available

    Mặc định:

    __is_available = True
    Getter / Setter
    base_price

    Có:

    @property

    để đọc giá.

    Có:

    @base_price.setter

    để kiểm tra:

    Giá phải > 0
    Sai → giữ giá cũ
    is_available

    Chỉ cần getter.

    Không cho sửa:

    item.is_available = False

    Thay đổi bằng method.

    Instance Methods
    toggle_availability()

    Đổi trạng thái:

    True -> False
    False -> True
    calculate_selling_price()

    Công thức:

    giá bán = giá gốc + giá gốc * service_charge
    Class Method
    update_service_charge()

    Dùng:

    @classmethod

    Thay đổi:

    cls.service_charge

    Áp dụng toàn hệ thống.

    Static Method
    is_valid_item_id()

    Kiểm tra:

    CF01
    TE02
    JU99

    Hợp lệ.

    Sai:

    cf01
    RCA1
    CF100
"""
class MenuItem:


    # Class Attribute
    service_charge = 0.0



    def __init__(self, item_id, item_name, base_price):

        self.item_id = item_id
        self.item_name = item_name

        # private
        self.__base_price = base_price
        self.__is_available = True




    # ===== GETTER =====


    @property
    def base_price(self):

        return self.__base_price



    @base_price.setter
    def base_price(self, new_price):

        if new_price > 0:

            self.__base_price = new_price

            print(
                "Cập nhật giá gốc thành công!"
            )

        else:

            print(
                "Giá đồ uống phải lớn hơn 0!"
            )

            print(
                "Giá cũ được giữ nguyên."
            )



    @property
    def is_available(self):

        return self.__is_available



    # ===== INSTANCE METHOD =====


    def toggle_availability(self):

        self.__is_available = not self.__is_available



    def calculate_selling_price(self):

        return (
            self.__base_price +
            self.__base_price *
            MenuItem.service_charge
        )



    # ===== CLASS METHOD =====


    @classmethod
    def update_service_charge(cls,new_rate):

        if new_rate >= 0:

            cls.service_charge = new_rate

            print(
                "Cập nhật phụ phí dịch vụ thành công!"
            )

        else:

            print(
                "Phụ phí không hợp lệ!"
            )



    # ===== STATIC METHOD =====


    @staticmethod
    def is_valid_item_id(item_code):

        if len(item_code) != 4:

            return False


        if not item_code[:2].isupper():

            return False


        if not item_code[:2].isalpha():

            return False


        if not item_code[2:].isdigit():

            return False


        return True





# =============================
# DATABASE OBJECT
# =============================


menu_db = [

    MenuItem(
        "CF01",
        "Cà Phê Đen",
        30000
    ),

    MenuItem(
        "CF02",
        "Bạc Xỉu",
        45000
    ),

    MenuItem(
        "TE01",
        "Trà Đào Cam Sả",
        50000
    )

]





# =============================
# MAIN PROGRAM
# =============================


while True:


    print("""
===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====

1. Xem thực đơn & Giá niêm yết
2. Thêm món mới vào menu
3. Cập nhật trạng thái
4. Điều chỉnh giá gốc
5. Cập nhật phụ phí dịch vụ
6. Thoát

""")


    choice = input(
        "Chọn chức năng: "
    )



# =============================
# 1. XEM MENU
# =============================


    if choice == "1":


        print(
            "\n--- THỰC ĐƠN ---"
        )


        for index,item in enumerate(menu_db,1):


            status = (
                "Đang bán"
                if item.is_available
                else
                "Hết hàng"
            )


            print(
                f"{index}. "
                f"Mã: {item.item_id} | "
                f"Tên: {item.item_name} | "
                f"Trạng thái: {status} | "
                f"Giá: {item.calculate_selling_price():,.0f} VNĐ"
            )





# =============================
# 2. THÊM MÓN
# =============================


    elif choice == "2":


        code = input(
            "Nhập mã món: "
        )


        if not MenuItem.is_valid_item_id(code):

            print(
                "Mã món không hợp lệ!"
            )

            continue



        exists = False


        for item in menu_db:

            if item.item_id == code:

                exists = True



        if exists:

            print(
                "Mã món đã tồn tại!"
            )

            continue



        name = input(
            "Nhập tên món: "
        )


        price = int(
            input(
                "Nhập giá gốc: "
            )
        )



        menu_db.append(

            MenuItem(
                code,
                name.title(),
                price
            )

        )


        print(
            "Thêm món mới thành công!"
        )





# =============================
# 3. ĐỔI TRẠNG THÁI
# =============================


    elif choice == "3":


        code = input(
            "Nhập mã món: "
        )


        for item in menu_db:


            if item.item_id == code:


                item.toggle_availability()


                print(
                    "Đã cập nhật trạng thái!"
                )





# =============================
# 4. ĐỔI GIÁ
# =============================


    elif choice == "4":


        code = input(
            "Nhập mã món: "
        )


        new_price = int(
            input(
                "Nhập giá mới: "
            )
        )


        for item in menu_db:


            if item.item_id == code:


                item.base_price = new_price





# =============================
# 5. UPDATE SERVICE CHARGE
# =============================


    elif choice == "5":


        print(
            f"Phụ phí hiện tại: {MenuItem.service_charge*100}%"
        )


        rate = float(
            input(
                "Nhập phụ phí mới: "
            )
        )


        MenuItem.update_service_charge(rate)





# =============================
# 6. EXIT
# =============================


    elif choice == "6":


        print(
            "Cảm ơn bạn đã sử dụng hệ thống!"
        )

        break



    else:

        print(
            "Lựa chọn không hợp lệ!"
        )