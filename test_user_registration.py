import pytest
from user_registration import validate_age

@pytest.mark.parametrize("input_age, expected_result, expected_message", [
    ("18", True, "年龄验证通过"),
    ("19", True, "年龄验证通过"),
    ("25", True, "年龄验证通过"),
    ("119", True, "年龄验证通过"),
    ("120", True, "年龄验证通过"),
    ("17", False, "年龄必须大于等于 18 岁"),
    ("-5", False, "年龄必须大于等于 18 岁"),
    ("121", False, "年龄必须小于等于 120 岁"),
    ("999", False, "年龄必须小于等于 120 岁"),
    ("18.5", False, "请输入有效的整数年龄"),
    ("abc", False, "请输入有效的整数年龄"),
    ("二十五", False, "请输入有效的整数年龄"),
    ("!@#", False, "请输入有效的整数年龄"),
    ("", False, "年龄为必填项"),
])
def test_age_validation(input_age, expected_result, expected_message):
    is_valid, message = validate_age(input_age)
    assert is_valid == expected_result
    assert message == expected_message