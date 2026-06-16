import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

ERROR_DEVICE_NOT_FOUND = (
    "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!"
)

ERROR_INVALID_INDEX = (
    "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!"
)

ERROR_NEW_SMALLER_THAN_OLD = (
    "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!"
)

ERROR_ALREADY_OVERLOAD = (
    "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!"
)

ERROR_INVALID_MENU = (
    "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
)
devices_list = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1000,
            "new_index": 7500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 500,
            "new_index": 2500,
            "status": "Normal"
        },
        {
            "id": "M03",
            "location": "Packaging Zone",
            "old_index": 1200,
            "new_index": 3000,
            "status": "Normal"
        }
    ]

def find_device(devices_list, device_id):
    """
find ticket

Args:
    tickets (str): the id need to find
    ticket_id (str): the id use to compare

Returns:
    bool:
        true => ticket found
        false => ticket not found
"""
    for device in devices_list:
        if device["id"] == device_id:
            return device
    return None


def show_devices(devices_list):
    """
    input a valid non negative number

    Args:
        message (str): input prompt message

    Returns:
        float:
            validated number greater than or equal to zero
    """
    logger.debug("Displaying devices list")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(
        f"{'ID':<10}"
        f"{'LOCATION':<30}"
        f"{'OLD INDEX':>15}"
        f"{'NEW INDEX':>15}"
        f"{'STATUS':>15}"
    )

    print("-" * 85)

    for device in devices_list:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<30}"
            f"{device['old_index']:>15.2f}"
            f"{device['new_index']:>15.2f}"
            f"{device['status']:>15}"
        )


def input_non_negative_number(message):
    """
    update electricity indices for a device

    Args:
        devices_list (list): list of device records

    Returns:
        None:
            update device data directly in memory
    """
    while True:
        try:
            value = float(input(message))

            if value < 0:
                raise ValueError

            return value

        except ValueError:
            logger.error(ERROR_INVALID_INDEX)
            print(ERROR_INVALID_INDEX)


def update_indices(devices_list):
    """
    update electricity indices for a device

    Args:
        devices_list (list): list of device records

    Returns:
        None:
            update device data directly in memory
    """
    logger.debug("Updating device indices")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    device_id = input(
        "Nhập mã thiết bị cần cập nhật chỉ số: "
    ).strip()

    device = find_device(devices_list, device_id)

    if device is None:
        logger.error(ERROR_DEVICE_NOT_FOUND)
        print(ERROR_DEVICE_NOT_FOUND)
        return

    old_index = input_non_negative_number(
        "Nhập chỉ số cũ: "
    )

    while True:
        new_index = input_non_negative_number(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:
            logger.error(ERROR_NEW_SMALLER_THAN_OLD)
            print(ERROR_NEW_SMALLER_THAN_OLD)
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logger.info(
        f"[Thành công]: Đã check-in số liệu cho thiết bị {device_id}"
    )

    print(
        f"[Thành công]: Đã cập nhật chỉ số cho thiết bị {device_id}"
    )


def trigger_overload_alert(devices_list):
    """
    activate overload status for a device

    Args:
        devices_list (list): list of device records

    Returns:
        None:
            update device status if consumption exceeds limit
    """
    logger.debug("Checking overload condition")

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    device_id = input(
        "Nhập mã thiết bị cần kích hoạt cảnh báo: "
    ).strip()

    device = find_device(devices_list, device_id)

    if device is None:
        logger.error(ERROR_DEVICE_NOT_FOUND)
        print(ERROR_DEVICE_NOT_FOUND)
        return

    if device["status"] == "Overload":
        logger.error(ERROR_ALREADY_OVERLOAD)
        print(ERROR_ALREADY_OVERLOAD)
        return

    consumption = (
        device["new_index"]
        - device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logger.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn."
        )

        print(
            f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD"
        )

    else:
        print(
            f"Thiết bị {device_id} chưa vượt ngưỡng 5000 kWh."
        )


def calculate_energy_financials(devices_list):
    """
    calculate total energy usage and electricity cost

    Args:
        devices_list (list): list of device records

    Returns:
        tuple:
            total_kwh (float):
                total energy consumption

            discount_percent (float):
                discount percentage applied

            final_amount (float):
                total payment after discount
    """
    logger.debug(
        f"Calculating financials for {len(devices_list)} devices"
    )

    if not devices_list:
        return (0.0, 0.0, 0.0)

    total_kwh = 0.0

    for device in devices_list:
        total_kwh += (
            device["new_index"]
            - device["old_index"]
        )

    unit_price = 3000

    total_amount = total_kwh * unit_price

    discount_percent = 0.0

    if total_kwh >= 50000:
        discount_percent = 3.0

    final_amount = (
        total_amount
        * (100 - discount_percent)
        / 100
    )

    return (
        total_kwh,
        discount_percent,
        final_amount
    )


def show_financial_report(devices_list):
    """
    display energy financial report

    Args:
        devices_list (list): list of device records

    Returns:
        None:
            print financial report to console
    """
    total_kwh, discount, final_amount = (
        calculate_energy_financials(devices_list)
    )

    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")

    print(f"Tổng điện tiêu thụ : {total_kwh:,.2f} kWh")
    print(f"Chiết khấu         : {discount:.2f}%")
    print(f"Tổng tiền phải trả : {final_amount:,.0f} VND")


def get_menu_choice():
    """
    get and validate menu option

    Args:
        None

    Returns:
        int:
            menu option from 1 to 5
    """
    while True:
        try:
            choice = int(input("\nNhập lựa chọn: "))

            if choice not in range(1, 6):
                raise ValueError

            return choice

        except ValueError:
            logger.error(ERROR_INVALID_MENU)
            print(ERROR_INVALID_MENU)


def main():

    while True:
        print("\n========== SMART ENERGY MONITOR ==========")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng điện & chi phí")
        print("5. Thoát")

        choice = get_menu_choice()

        match choice:
            case 1:
                show_devices(devices_list)

            case 2:
                update_indices(devices_list)

            case 3:
                trigger_overload_alert(devices_list)

            case 4:
                show_financial_report(devices_list)

            case 5:
                print("Thoát chương trình.")
                break


if __name__ == "__main__":
    main()