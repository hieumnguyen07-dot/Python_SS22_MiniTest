import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

def get_discount_rate(tier: str, quantity: int) -> float:
    """Trả về tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng"""
    logger.debug(f"Đang tính toán chiết khấu cho hạng {tier} với số lượng {quantity}")
    
    if quantity <= 0:
        logger.error(f"Dữ liệu không hợp lệ: quantity={quantity}")
        raise ValueError("Quantity must be positive")

    tiers = {
        "silver": 0.05,
        "gold": 0.10,
        "diamond": 0.15
    }
    
    rate = tiers.get(tier.lower(), 0.0)

    if quantity >= 50:
        rate += 0.05
        logger.debug(f"Đã cộng thêm 0.05 chiết khấu do mua số lượng lớn. Rate mới: {rate}")
        
    return rate

def calculate_agency_total(price: float, quantity: int, tier: str) -> float:
    """Tính tổng tiền sau chiết khấu cho đại lý"""
    if price < 0:
        logger.error(f"Đơn giá không hợp lệ: price={price}")
        raise ValueError("Đơn giá không được âm")
        
    try:
        rate = get_discount_rate(tier, quantity)
        final_price = price * (1 - rate) * quantity
        logger.info(f"Kết quả tính toán: Tier={tier}, Qty={quantity}, Final Price={final_price:.2f}")
        return final_price
    except ValueError as e:
        logger.error(f"Lỗi tính toán: {e}")
        return 0.0

if __name__ == "__main__":
    try:
        calculate_agency_total(100, 50, "gold")
        calculate_agency_total(100, -5, "silver")
    except ValueError as e:
        print(f"Đã chặn lỗi thành công: {e}")