# Hợp đồng dữ liệu M0
Đây là thiết kế đề xuất ban đâu, chưa phải API triển khai

## 1. Bài toán số học

Đầu vào :
{
    "type": "arithmetic",
    "operation": "add",
    "a": 2,
    "b": 3
}

- type: loại bài toán.
- operation: add, subtract, multiply hoặc divide.
- a, b: hai số hữu hạn; không nhận chuỗi hoặc boolean.
- Phép chia yêu cầu b khác 0.

## 2. Phương trình ax + b = 0
Đầu vào:
{
    "type": "linear_equation",
    "a": 2,
    "b": -6
}
- a, b: hai số hữu hạn.
- Nếu a khác 0: có một nghiệm x = - b/a.
- Nếu a = 0 và b = 0: có vô số nghiệm.
- Nếu a = 0 và b khác 0 : vô nghiệm.

## 3. Đầu ra
Ví dụ kết quả phép cộng:
{
    "status": "success",
    "answer": 5,
    "assumption":[],
    "verification": {
        "passed": true
    },
    "limitaions": [],
    "elapsed_time": 0.001
}

- status: success, invalid_input hoặc verification_failed.
- answer: kết quả; null khi dữ liệu sai hoặc kiểm chứng thất bại.
- assumptions: các giả định đã sử dụng.
- verification.passed: true, false hoặc null nếu chưa kiểm chứng.
- limitations: giới hạn của kết quả.
- elapsed_time: thời gian xử lý, tính bằng giây.
- errors: danh sách thống báo lỗi; rỗng khi thành công.
- khi tính toán gặp lỗi số học, status là verification_failed, answer là null và verification.passed là false.
Vô nghiệm và vô số nghiệm là kết quả toán học hợp lệ,
không phải lỗi dữ liệu.

## 4. Kết quả phương trình

Trường answer cho phương trình là một object:
- Một nghiệm: {"solution_type": "unique","x":3}
- Vô nghiệm: {"solution_type": "none", "x": null}
- Vô số nghiệm: {solution_type": "infinite", "x":null}

Với dữ liệu không hợp lệ:
- status là invalid_input.
- answer là null.
- verification.passed là null