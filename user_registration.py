def validate_age(age_str):
    if not age_str.strip():
        return False, "年龄为必填项"
    try:
        age = int(age_str)
    except ValueError:
        return False, "请输入有效的整数年龄"
    min_age = 18
    max_age = 120
    if age < min_age:
        return False, f"年龄必须大于等于 {min_age} 岁"
    if age > max_age:
        return False, f"年龄必须小于等于 {max_age} 岁"
    return True, "年龄验证通过"