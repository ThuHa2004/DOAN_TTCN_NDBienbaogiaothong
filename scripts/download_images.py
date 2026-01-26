from icrawler.builtin import GoogleImageCrawler
import os
import sys
sys.path.append('..')

from utils.vn_traffic_signs_simple import VN_TRAFFIC_SIGNS_SIMPLE

def download_sign_images(sign_code, sign_name, num_images=50):
    """
    Download ảnh biển báo từ Google Images
    
    Args:
        sign_code: Mã biển báo (VD: CAM_01)
        sign_name: Tên biển báo (VD: Cấm đi ngược chiều)
        num_images: Số ảnh cần download
    """
    # Tạo thư mục lưu
    output_dir = f'../data/raw/vn_signs/{sign_code}'
    os.makedirs(output_dir, exist_ok=True)
    
    # Các từ khóa tìm kiếm (càng nhiều từ khóa, càng đa dạng ảnh)
    search_keywords = [
        f"biển báo {sign_name}",
        f"biển báo {sign_name} việt nam",
        f"{sign_name} giao thông",
        f"biển {sign_name} đường phố",
        f"traffic sign {sign_name} vietnam",
    ]
    
    print(f"\n{'='*60}")
    print(f"📥 Đang download: {sign_code} - {sign_name}")
    print(f"{'='*60}")
    
    total_downloaded = 0
    images_per_keyword = num_images // len(search_keywords)
    
    for keyword in search_keywords:
        try:
            print(f"  🔍 Tìm kiếm: '{keyword}'")
            
            google_crawler = GoogleImageCrawler(
                storage={'root_dir': output_dir},
                feeder_threads=1,
                parser_threads=1,
                downloader_threads=4
            )
            
            google_crawler.crawl(
                keyword=keyword,
                max_num=images_per_keyword,
                min_size=(100, 100),  # Kích thước tối thiểu
                file_idx_offset='auto'
            )
            
            # Đếm số ảnh đã download
            current_count = len([f for f in os.listdir(output_dir) 
                                if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
            downloaded_now = current_count - total_downloaded
            total_downloaded = current_count
            
            print(f"    ✓ Downloaded {downloaded_now} ảnh")
            
        except Exception as e:
            print(f"    ⚠️  Lỗi: {e}")
    
    print(f"\n✅ Hoàn thành: {total_downloaded} ảnh cho {sign_code}")
    return total_downloaded

def main():
    """Download tất cả biển báo"""
    print("\n" + "="*60)
    print("🚀 BÁT ĐẦU DOWNLOAD BIỂN BÁO GIAO THÔNG VIỆT NAM")
    print("="*60)
    
    total_signs = len(VN_TRAFFIC_SIGNS_SIMPLE)
    total_images = 0
    
    for idx, (sign_code, sign_name) in enumerate(VN_TRAFFIC_SIGNS_SIMPLE.items(), 1):
        print(f"\n[{idx}/{total_signs}]")
        
        num_downloaded = download_sign_images(
            sign_code=sign_code,
            sign_name=sign_name,
            num_images=50  # Mỗi loại 50 ảnh
        )
        
        total_images += num_downloaded
    
    print("\n" + "="*60)
    print("🎉 HOÀN THÀNH!")
    print("="*60)
    print(f"✓ Tổng số loại biển báo: {total_signs}")
    print(f"✓ Tổng số ảnh đã download: {total_images}")
    print(f"✓ Trung bình: {total_images//total_signs} ảnh/loại")
    print(f"✓ Thư mục lưu: data/raw/vn_signs/")
    print("="*60)

if __name__ == "__main__":
    main()