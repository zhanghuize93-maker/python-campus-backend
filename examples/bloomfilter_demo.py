from pybloom_live import BloomFilter

# 创建一个 Bloom Filter 对象
# capacity 是预计存储的变量的数量，false_positive_rate 是期望的误判率
bloom_filter = BloomFilter(capacity=10000, error_rate=0.01)

# 添加元素、创建缓存变量
bloom_filter.add("apple")
bloom_filter.add("banana")
bloom_filter.add("cherry")

# 正确的查询方式
if "apple" in bloom_filter:  # 使用 in 关键字
    print("apple exists")

if "pear" in bloom_filter:  # 使用 in 关键字
    print("pear exists")
else:
    # 从数据中读取
    # 如果有就赋值
    # 如果没有就给空值
    bloom_filter.add("pear")
    if "pear" in bloom_filter:  # 使用 in 关键字
        print("pear exists")
