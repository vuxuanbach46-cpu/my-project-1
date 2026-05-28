# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# # Cập nhật giá bán
product_info = list(product_info)
product_info[3] = 279000
product_info = tuple(product_info)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
# print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)





# Ban đầu product_info  có 1 sản phẩm
# Sản phẩm SP001 đang nằm ở vị trí 0 
# product_code = product_info[1] dòng này lấy sai mã sản phẩm vì SP001 đang nằm ỏ vị trí số 0
# Áo polo nam" đang nằm ở vị trí 1  . dòng code lấy sai tên sản phẩm do sai vị trí index
# Dòng đếm phẩn tử của product_info thì phải dùng hàm len . length chỉ có trong js . 
# product_info[3] = 279000 dòng này k hợp lệ vì tuple nội bất xuất ngoại bất nhập