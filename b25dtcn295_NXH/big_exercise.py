
import json
import os
DATA_FILE = "data.json"
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        danh_sach = json.load(f)
    print(f"  [OK] Da tai {len(danh_sach)} sinh vien tu '{DATA_FILE}'.")
else:
    print(f"  [!] Khong tim thay '{DATA_FILE}'. Khoi tao danh sach trong.")
    danh_sach = []
while True:
    print("\n" + "=" * 52)
    print("      QUAN LY SINH VIEN - HE THONG CLI")
    print("=" * 52)
    print("  1. Hien thi danh sach sinh vien")
    print("  2. Them moi sinh vien")
    print("  3. Cap nhat thong tin sinh vien")
    print("  4. Xoa sinh vien")
    print("  5. Tim kiem sinh vien")
    print("  6. Sap xep danh sach sinh vien")
    print("  7. Thong ke diem TB")
    print("  8. Liet ke SV diem TB cao nhat / thap nhat")
    print("  9. Phan loai hoc luc sinh vien")
    print("  0. Thoat")
    print("=" * 52)
    lua_chon = input("  >> Nhap lua chon (0-9): ").strip()
    match lua_chon:
        case "0":
            print("\n  Cam on ban da su dung chuong trinh. Tam biet!")
            break
        case "1":
            print("\n===== DANH SACH SINH VIEN =====")
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    danh_sach = json.load(f)
            if not danh_sach:
                print("  (Danh sach trong)")
            else:
                header = f"{'STT':<5} {'Ma SV':<10} {'Ho va Ten':<20} {'Toan':>6} {'Ly':>6} {'Hoa':>6} {'Diem TB':>8} {'Xep Loai':<12}"
                sep = "-" * len(header)
                print(sep)
                print(header)
                print(sep)
                for i, sv in enumerate(danh_sach, 1):
                    print(
                        f"{i:<5} {sv['id']:<10} {sv['ten']:<20} "
                        f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
                        f"{sv['diem_tb']:>8.2f} {sv['xep_loai']:<12}"
                    )
                print(sep)
                print(f"  Tong so: {len(danh_sach)} sinh vien.")
        case "2":
            print("\n===== THEM MOI SINH VIEN =====")
            ma_sv = input("  Nhap Ma SV: ").strip().upper()
            if not ma_sv:
                print("  [!] Ma SV khong duoc de trong.")
            else:
                trung = False
                for sv in danh_sach:
                    if sv["id"] == ma_sv:
                        trung = True
                        break
                if trung:
                    print(f"  [!] Ma SV '{ma_sv}' da ton tai. Khong the them.")
                else:
                    ten = input("  Nhap Ho va Ten: ").strip()
                    if not ten:
                        print("  [!] Ten khong duoc de trong.")
                    else:
                        diem_toan_str = input("  Nhap diem Toan (0-10): ").strip()
                        while not diem_toan_str.replace(".", "", 1).isdigit() or not (0.0 <= float(diem_toan_str) <= 10.0):
                            print("  [!] Diem khong hop le. Nhap lai (0-10).")
                            diem_toan_str = input("  Nhap diem Toan (0-10): ").strip()
                        diem_toan = float(diem_toan_str)
                        diem_ly_str = input("  Nhap diem Ly (0-10): ").strip()

                        while not diem_ly_str.replace(".", "", 1).isdigit() or not (0.0 <= float(diem_ly_str) <= 10.0):
                            print("  [!] Diem khong hop le. Nhap lai (0-10).")
                            diem_ly_str = input("  Nhap diem Ly (0-10): ").strip()
                        diem_ly = float(diem_ly_str)
                        diem_hoa_str = input("  Nhap diem Hoa (0-10): ").strip()

                        while not diem_hoa_str.replace(".", "", 1).isdigit() or not (0.0 <= float(diem_hoa_str) <= 10.0):
                            print("  [!] Diem khong hop le. Nhap lai (0-10).")
                            diem_hoa_str = input("  Nhap diem Hoa (0-10): ").strip()
                        diem_hoa = float(diem_hoa_str)
                        diem_tb = round((diem_toan + diem_ly + diem_hoa) / 3, 2)

                        if diem_tb >= 8.0:
                            xep_loai = "Gioi"
                        elif diem_tb >= 7.0:
                            xep_loai = "Kha"
                        elif diem_tb >= 5.0:
                            xep_loai = "TrungBinh"
                        else:
                            xep_loai = "Yeu"
                        danh_sach.append({
                            "id": ma_sv,
                            "ten": ten,
                            "diem_toan": diem_toan,
                            "diem_ly": diem_ly,
                            "diem_hoa": diem_hoa,
                            "diem_tb": diem_tb,
                            "xep_loai": xep_loai
                        })
                        with open(DATA_FILE, "w", encoding="utf-8") as f:
                            json.dump(danh_sach, f, ensure_ascii=False, indent=4)
                        print(f"  [OK] Da them '{ten}' | Diem TB: {diem_tb} | Xep loai: {xep_loai}")
        case "3":
            print("\n===== CAP NHAT SINH VIEN =====")
            ma_sv = input("  Nhap Ma SV can cap nhat: ").strip().upper()
            sv_found = None

            for sv in danh_sach:
                if sv["id"] == ma_sv:
                    sv_found = sv
                    break

            if sv_found is None:
                print(f"  [!] Khong tim thay sinh vien voi Ma SV '{ma_sv}'.")
            else:
                print(f"  Tim thay: {sv_found['ten']} | Toan={sv_found['diem_toan']}, Ly={sv_found['diem_ly']}, Hoa={sv_found['diem_hoa']}")
                print("  (Nhan Enter de giu nguyen diem cu)")
                val = input(f"  Diem Toan moi [{sv_found['diem_toan']}]: ").strip()

                if val != "":
                    while not val.replace(".", "", 1).isdigit() or not (0.0 <= float(val) <= 10.0):
                        print("  [!] Diem khong hop le (0-10).")
                        val = input(f"  Diem Toan moi [{sv_found['diem_toan']}]: ").strip()
                        if val == "":
                            break
                    if val != "":
                        sv_found["diem_toan"] = float(val)
                val = input(f"  Diem Ly moi [{sv_found['diem_ly']}]: ").strip()

                if val != "":
                    while not val.replace(".", "", 1).isdigit() or not (0.0 <= float(val) <= 10.0):
                        print("  [!] Diem khong hop le (0-10).")
                        val = input(f"  Diem Ly moi [{sv_found['diem_ly']}]: ").strip()
                        if val == "":
                            break
                    if val != "":
                        sv_found["diem_ly"] = float(val)
                val = input(f"  Diem Hoa moi [{sv_found['diem_hoa']}]: ").strip()

                if val != "":
                    while not val.replace(".", "", 1).isdigit() or not (0.0 <= float(val) <= 10.0):
                        print("  [!] Diem khong hop le (0-10).")
                        val = input(f"  Diem Hoa moi [{sv_found['diem_hoa']}]: ").strip()
                        if val == "":
                            break
                    if val != "":
                        sv_found["diem_hoa"] = float(val)

                sv_found["diem_tb"] = round((sv_found["diem_toan"] + sv_found["diem_ly"] + sv_found["diem_hoa"]) / 3, 2)

                if sv_found["diem_tb"] >= 8.0:
                    sv_found["xep_loai"] = "Gioi"
                elif sv_found["diem_tb"] >= 7.0:
                    sv_found["xep_loai"] = "Kha"
                elif sv_found["diem_tb"] >= 5.0:
                    sv_found["xep_loai"] = "TrungBinh"
                else:
                    sv_found["xep_loai"] = "Yeu"
                with open(DATA_FILE, "w", encoding="utf-8") as f:
                    json.dump(danh_sach, f, ensure_ascii=False, indent=4)
                print(f"  [OK] Da cap nhat. Diem TB moi: {sv_found['diem_tb']} | Xep loai: {sv_found['xep_loai']}")
        case "4":
            print("\n===== XOA SINH VIEN =====")
            ma_sv = input("  Nhap Ma SV can xoa: ").strip().upper()
            sv_found = None

            for sv in danh_sach:
                if sv["id"] == ma_sv:
                    sv_found = sv
                    break

            if sv_found is None:
                print(f"  [!] Khong tim thay sinh vien voi Ma SV '{ma_sv}'.")
            else:
                print(f"  Tim thay: {sv_found['ten']} | Diem TB: {sv_found['diem_tb']}")
                xn = input("  Ban co chac muon xoa? (y/n): ").strip().lower()
                if xn == "y":
                    danh_sach.remove(sv_found)
                    with open(DATA_FILE, "w", encoding="utf-8") as f:
                        json.dump(danh_sach, f, ensure_ascii=False, indent=4)
                    print(f"  [OK] Da xoa sinh vien '{sv_found['ten']}'.")
                else:
                    print("  Huy thao tac xoa.")
        case "5":
            print("\n===== TIM KIEM SINH VIEN =====")
            print("  1. Tim theo Ma SV")
            print("  2. Tim theo Ten (gan dung)")
            chon_tim = input("  Chon (1/2): ").strip()
            ket_qua = None

            match chon_tim:
                case "1":
                    ma_sv = input("  Nhap Ma SV: ").strip().upper()
                    ket_qua = [s for s in danh_sach if s["id"] == ma_sv]
                case "2":
                    tu_khoa = input("  Nhap tu khoa ten: ").strip().lower()
                    ket_qua = [s for s in danh_sach if tu_khoa in s["ten"].lower()]
                case _:
                    print("  [!] Lua chon khong hop le.")
            if ket_qua is not None:
                print(f"\n  Ket qua tim kiem: {len(ket_qua)} sinh vien")

                if not ket_qua:
                    print("  (Khong tim thay ket qua phu hop)")
                else:
                    header = f"{'STT':<5} {'Ma SV':<10} {'Ho va Ten':<20} {'Toan':>6} {'Ly':>6} {'Hoa':>6} {'Diem TB':>8} {'Xep Loai':<12}"
                    sep = "-" * len(header)
                    print(sep)
                    print(header)
                    print(sep)
                    for i, sv in enumerate(ket_qua, 1):
                        print(
                            f"{i:<5} {sv['id']:<10} {sv['ten']:<20} "
                            f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
                            f"{sv['diem_tb']:>8.2f} {sv['xep_loai']:<12}"
                        )
                    print(sep)
        case "6":
            print("\n===== SAP XEP DANH SACH =====")
            print("  1. Sap xep theo Diem TB (giam dan)")
            print("  2. Sap xep theo Ten (A-Z)")
            chon_sx = input("  Chon (1/2): ").strip()

            match chon_sx:
                case "1":
                    danh_sach.sort(key=lambda s: s["diem_tb"], reverse=True)
                    print("  [OK] Da sap xep theo Diem TB giam dan.")
                case "2":
                    danh_sach.sort(key=lambda s: s["ten"].lower())
                    print("  [OK] Da sap xep theo Ten tang dan (A-Z).")
                case _:
                    print("  [!] Lua chon khong hop le.")
                    chon_sx = None

            if chon_sx in ("1", "2"):
                header = f"{'STT':<5} {'Ma SV':<10} {'Ho va Ten':<20} {'Toan':>6} {'Ly':>6} {'Hoa':>6} {'Diem TB':>8} {'Xep Loai':<12}"
                sep = "-" * len(header)
                print(sep)
                print(header)
                print(sep)
                for i, sv in enumerate(danh_sach, 1):
                    print(
                        f"{i:<5} {sv['id']:<10} {sv['ten']:<20} "
                        f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
                        f"{sv['diem_tb']:>8.2f} {sv['xep_loai']:<12}"
                    )
                print(sep)
        case "7":
            print("\n===== THONG KE DIEM TB =====")
            if not danh_sach:
                print("  Danh sach trong.")
            else:
                dem_gioi = 0
                dem_kha  = 0
                dem_tb   = 0
                dem_yeu  = 0
                for sv in danh_sach:
                    if sv["diem_tb"] >= 8.0:
                        dem_gioi += 1
                    elif sv["diem_tb"] >= 7.0:
                        dem_kha += 1
                    elif sv["diem_tb"] >= 5.0:
                        dem_tb += 1
                    else:
                        dem_yeu += 1

                tong = len(danh_sach)
                print(f"  {'Xep loai':<15} {'So luong':>8} {'Ty le':>8}")
                print(f"  {'-' * 35}")
                print(f"  {'Gioi':<15} {dem_gioi:>8} {dem_gioi / tong * 100:>7.1f}%")
                print(f"  {'Kha':<15} {dem_kha:>8}  {dem_kha  / tong * 100:>7.1f}%")
                print(f"  {'Trung Binh':<15} {dem_tb:>8}  {dem_tb   / tong * 100:>7.1f}%")
                print(f"  {'Yeu':<15} {dem_yeu:>8}  {dem_yeu  / tong * 100:>7.1f}%")
                print(f"  {'-' * 35}")
                print(f"  {'Tong cong':<15} {tong:>8}")
        case "8":
            print("\n===== SINH VIEN DIEM TB CAO NHAT / THAP NHAT =====")
            if not danh_sach:
                print("  Danh sach trong.")
            else:
                diem_max = danh_sach[0]["diem_tb"]
                diem_min = danh_sach[0]["diem_tb"]

                for sv in danh_sach:
                    if sv["diem_tb"] > diem_max:
                        diem_max = sv["diem_tb"]
                    if sv["diem_tb"] < diem_min:
                        diem_min = sv["diem_tb"]

                sv_cao  = [s for s in danh_sach if s["diem_tb"] == diem_max]
                sv_thap = [s for s in danh_sach if s["diem_tb"] == diem_min]
                header = f"{'STT':<5} {'Ma SV':<10} {'Ho va Ten':<20} {'Toan':>6} {'Ly':>6} {'Hoa':>6} {'Diem TB':>8} {'Xep Loai':<12}"
                sep = "-" * len(header)

                print(f"\n  >> Sinh vien co Diem TB CAO NHAT ({diem_max}):")
                print(sep); print(header); print(sep)
                for i, sv in enumerate(sv_cao, 1):
                    print(
                        f"{i:<5} {sv['id']:<10} {sv['ten']:<20} "
                        f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
                        f"{sv['diem_tb']:>8.2f} {sv['xep_loai']:<12}"
                    )

                print(sep)
                print(f"\n  >> Sinh vien co Diem TB THAP NHAT ({diem_min}):")
                print(sep); print(header); print(sep)
                for i, sv in enumerate(sv_thap, 1):
                    print(
                        f"{i:<5} {sv['id']:<10} {sv['ten']:<20} "
                        f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
                        f"{sv['diem_tb']:>8.2f} {sv['xep_loai']:<12}"
                    )
                print(sep)
        case "9":
            print("\n===== PHAN LOAI HOC LUC SINH VIEN =====")
            if not danh_sach:
                print("  Danh sach trong.")
            else:
                nhom_gioi = []
                nhom_kha  = []
                nhom_tb   = []
                nhom_yeu  = []
                for sv in danh_sach:
                    if sv["diem_tb"] >= 8.0:
                        sv["xep_loai"] = "Gioi"
                        nhom_gioi.append(sv)
                    elif sv["diem_tb"] >= 7.0:
                        sv["xep_loai"] = "Kha"
                        nhom_kha.append(sv)
                    elif sv["diem_tb"] >= 5.0:
                        sv["xep_loai"] = "TrungBinh"
                        nhom_tb.append(sv)
                    else:
                        sv["xep_loai"] = "Yeu"
                        nhom_yeu.append(sv)

                header = f"{'STT':<5} {'Ma SV':<10} {'Ho va Ten':<20} {'Toan':>6} {'Ly':>6} {'Hoa':>6} {'Diem TB':>8} {'Xep Loai':<12}"
                sep = "-" * len(header)
                
                for ten_nhom, nhom in [("GIOI", nhom_gioi), ("KHA", nhom_kha), ("TRUNG BINH", nhom_tb), ("YEU", nhom_yeu)]:
                    print(f"\n  --- {ten_nhom} ({len(nhom)} sinh vien) ---")
                    if not nhom:
                        print("  (Khong co sinh vien)")
                    else:
                        print(sep); print(header); print(sep)
                        for i, sv in enumerate(nhom, 1):
                            print(
                                f"{i:<5} {sv['id']:<10} {sv['ten']:<20} "
                                f"{sv['diem_toan']:>6.1f} {sv['diem_ly']:>6.1f} {sv['diem_hoa']:>6.1f} "
                                f"{sv['diem_tb']:>8.2f} {sv['xep_loai']:<12}"
                            )
                        print(sep)
                with open(DATA_FILE, "w", encoding="utf-8") as f:
                    json.dump(danh_sach, f, ensure_ascii=False, indent=4)
        case _:
            print("  [!] Lua chon khong hop le. Vui long nhap lai (0-9).")
    input("\n  [Enter de tiep tuc...]")

print(os.getcwd())