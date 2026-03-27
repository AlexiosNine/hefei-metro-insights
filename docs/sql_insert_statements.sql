-- 合肥地铁站点业务数据洞察平台 - SQL插入语句
-- 数据库: SQLite

-- ============================================
-- 1. 站点数据 (stations)
-- ============================================

INSERT INTO stations (id, name, line, location, status) VALUES
(1, '合肥南站', '1号线/4号线/5号线', '包河区', 'active'),
(2, '合肥西站', '3号线', '蜀山区', 'active'),
(3, '大东门站', '1号线/2号线', '瑶海区', 'active'),
(4, '三里庵站', '2号线', '蜀山区', 'active'),
(5, '包公园站', '1号线', '包河区', 'active'),
(6, '合肥站', '1号线/3号线', '瑶海区', 'active'),
(7, '天鹅湖站', '3号线/4号线', '政务区', 'active'),
(8, '五里墩站', '2号线', '蜀山区', 'active');

-- ============================================
-- 2. 商品数据 (products)
-- ============================================

-- 饮料类
INSERT INTO products (id, name, category, unit_price, stock, min_stock) VALUES
(1, '矿泉水', '饮料类', 3.0, 500, 50),
(2, '可乐', '饮料类', 5.0, 300, 30),
(3, '咖啡', '饮料类', 12.0, 200, 20),
(4, '果汁', '饮料类', 8.0, 250, 25);

-- 食品类
INSERT INTO products (id, name, category, unit_price, stock, min_stock) VALUES
(5, '面包', '食品类', 8.0, 150, 15),
(6, '饼干', '食品类', 6.0, 200, 20),
(7, '零食礼包', '食品类', 25.0, 100, 10),
(8, '三明治', '食品类', 15.0, 80, 10);

-- 电子类
INSERT INTO products (id, name, category, unit_price, stock, min_stock) VALUES
(9, '充电宝', '电子类', 89.0, 50, 5),
(10, '数据线', '电子类', 25.0, 100, 10),
(11, '耳机', '电子类', 129.0, 30, 5);

-- 日用品类
INSERT INTO products (id, name, category, unit_price, stock, min_stock) VALUES
(12, '雨伞', '日用品类', 35.0, 60, 10),
(13, '纸巾', '日用品类', 3.0, 400, 40),
(14, '口罩', '日用品类', 2.0, 500, 50);

-- ============================================
-- 3. 客流记录数据 (passenger_records)
-- ============================================

-- 合肥南站 - 今日客流 (高流量站点)
INSERT INTO passenger_records (station_id, record_time, passenger_count, period) VALUES
(1, datetime('now', 'start of day', '+0 hours'), 1200, 'other'),
(1, datetime('now', 'start of day', '+1 hours'), 800, 'other'),
(1, datetime('now', 'start of day', '+2 hours'), 600, 'other'),
(1, datetime('now', 'start of day', '+3 hours'), 400, 'other'),
(1, datetime('now', 'start of day', '+4 hours'), 300, 'other'),
(1, datetime('now', 'start of day', '+5 hours'), 500, 'other'),
(1, datetime('now', 'start of day', '+6 hours'), 1500, 'morning_peak'),
(1, datetime('now', 'start of day', '+7 hours'), 2800, 'morning_peak'),
(1, datetime('now', 'start of day', '+8 hours'), 2200, 'morning_peak'),
(1, datetime('now', 'start of day', '+9 hours'), 1800, 'other'),
(1, datetime('now', 'start of day', '+10 hours'), 1600, 'other'),
(1, datetime('now', 'start of day', '+11 hours'), 2000, 'noon'),
(1, datetime('now', 'start of day', '+12 hours'), 2400, 'noon'),
(1, datetime('now', 'start of day', '+13 hours'), 2200, 'noon'),
(1, datetime('now', 'start of day', '+14 hours'), 1800, 'other'),
(1, datetime('now', 'start of day', '+15 hours'), 1600, 'other'),
(1, datetime('now', 'start of day', '+16 hours'), 2000, 'other'),
(1, datetime('now', 'start of day', '+17 hours'), 2800, 'evening_peak'),
(1, datetime('now', 'start of day', '+18 hours'), 3200, 'evening_peak'),
(1, datetime('now', 'start of day', '+19 hours'), 2400, 'evening_peak'),
(1, datetime('now', 'start of day', '+20 hours'), 1800, 'other'),
(1, datetime('now', 'start of day', '+21 hours'), 1200, 'other'),
(1, datetime('now', 'start of day', '+22 hours'), 800, 'other'),
(1, datetime('now', 'start of day', '+23 hours'), 400, 'other');

-- 合肥站 - 今日客流
INSERT INTO passenger_records (station_id, record_time, passenger_count, period) VALUES
(6, datetime('now', 'start of day', '+6 hours'), 1200, 'morning_peak'),
(6, datetime('now', 'start of day', '+7 hours'), 2500, 'morning_peak'),
(6, datetime('now', 'start of day', '+8 hours'), 2000, 'morning_peak'),
(6, datetime('now', 'start of day', '+11 hours'), 1800, 'noon'),
(6, datetime('now', 'start of day', '+12 hours'), 2200, 'noon'),
(6, datetime('now', 'start of day', '+13 hours'), 2000, 'noon'),
(6, datetime('now', 'start of day', '+17 hours'), 2600, 'evening_peak'),
(6, datetime('now', 'start of day', '+18 hours'), 3000, 'evening_peak'),
(6, datetime('now', 'start of day', '+19 hours'), 2200, 'evening_peak');

-- 大东门站 - 今日客流
INSERT INTO passenger_records (station_id, record_time, passenger_count, period) VALUES
(3, datetime('now', 'start of day', '+7 hours'), 1800, 'morning_peak'),
(3, datetime('now', 'start of day', '+8 hours'), 2200, 'morning_peak'),
(3, datetime('now', 'start of day', '+12 hours'), 1600, 'noon'),
(3, datetime('now', 'start of day', '+18 hours'), 2400, 'evening_peak'),
(3, datetime('now', 'start of day', '+19 hours'), 2000, 'evening_peak');

-- 三里庵站 - 今日客流
INSERT INTO passenger_records (station_id, record_time, passenger_count, period) VALUES
(4, datetime('now', 'start of day', '+7 hours'), 1500, 'morning_peak'),
(4, datetime('now', 'start of day', '+8 hours'), 1900, 'morning_peak'),
(4, datetime('now', 'start of day', '+12 hours'), 1400, 'noon'),
(4, datetime('now', 'start of day', '+18 hours'), 2100, 'evening_peak'),
(4, datetime('now', 'start of day', '+19 hours'), 1800, 'evening_peak');

-- 其他站点简化数据
INSERT INTO passenger_records (station_id, record_time, passenger_count, period) VALUES
(2, datetime('now', 'start of day', '+7 hours'), 1200, 'morning_peak'),
(2, datetime('now', 'start of day', '+8 hours'), 1500, 'morning_peak'),
(2, datetime('now', 'start of day', '+18 hours'), 1600, 'evening_peak'),
(5, datetime('now', 'start of day', '+7 hours'), 1000, 'morning_peak'),
(5, datetime('now', 'start of day', '+8 hours'), 1300, 'morning_peak'),
(5, datetime('now', 'start of day', '+18 hours'), 1400, 'evening_peak'),
(7, datetime('now', 'start of day', '+8 hours'), 1100, 'morning_peak'),
(7, datetime('now', 'start of day', '+9 hours'), 1400, 'morning_peak'),
(7, datetime('now', 'start of day', '+18 hours'), 1300, 'evening_peak'),
(8, datetime('now', 'start of day', '+8 hours'), 900, 'morning_peak'),
(8, datetime('now', 'start of day', '+9 hours'), 1200, 'morning_peak'),
(8, datetime('now', 'start of day', '+18 hours'), 1100, 'evening_peak');

-- ============================================
-- 4. 销售记录数据 (sales_records)
-- ============================================

-- 合肥南站销售记录
INSERT INTO sales_records (station_id, product_id, quantity, unit_price, total_price, sale_time) VALUES
(1, 1, 5, 3.0, 15.0, datetime('now', 'start of day', '+7 hours', '+15 minutes')),
(1, 3, 2, 12.0, 24.0, datetime('now', 'start of day', '+8 hours', '+30 minutes')),
(1, 5, 3, 8.0, 24.0, datetime('now', 'start of day', '+7 hours', '+45 minutes')),
(1, 9, 1, 89.0, 89.0, datetime('now', 'start of day', '+9 hours')),
(1, 1, 8, 3.0, 24.0, datetime('now', 'start of day', '+12 hours')),
(1, 2, 4, 5.0, 20.0, datetime('now', 'start of day', '+12 hours', '+30 minutes')),
(1, 3, 3, 12.0, 36.0, datetime('now', 'start of day', '+14 hours')),
(1, 10, 2, 25.0, 50.0, datetime('now', 'start of day', '+18 hours')),
(1, 1, 6, 3.0, 18.0, datetime('now', 'start of day', '+18 hours', '+30 minutes')),
(1, 7, 1, 25.0, 25.0, datetime('now', 'start of day', '+19 hours'));

-- 合肥站销售记录
INSERT INTO sales_records (station_id, product_id, quantity, unit_price, total_price, sale_time) VALUES
(6, 1, 6, 3.0, 18.0, datetime('now', 'start of day', '+7 hours')),
(6, 5, 4, 8.0, 32.0, datetime('now', 'start of day', '+7 hours', '+20 minutes')),
(6, 3, 2, 12.0, 24.0, datetime('now', 'start of day', '+8 hours')),
(6, 9, 1, 89.0, 89.0, datetime('now', 'start of day', '+9 hours')),
(6, 1, 10, 3.0, 30.0, datetime('now', 'start of day', '+12 hours')),
(6, 13, 5, 3.0, 15.0, datetime('now', 'start of day', '+12 hours', '+30 minutes')),
(6, 2, 3, 5.0, 15.0, datetime('now', 'start of day', '+13 hours')),
(6, 10, 2, 25.0, 50.0, datetime('now', 'start of day', '+18 hours')),
(6, 1, 7, 3.0, 21.0, datetime('now', 'start of day', '+18 hours', '+30 minutes')),
(6, 6, 3, 6.0, 18.0, datetime('now', 'start of day', '+19 hours'));

-- 大东门站销售记录
INSERT INTO sales_records (station_id, product_id, quantity, unit_price, total_price, sale_time) VALUES
(3, 1, 4, 3.0, 12.0, datetime('now', 'start of day', '+7 hours')),
(3, 3, 3, 12.0, 36.0, datetime('now', 'start of day', '+8 hours')),
(3, 5, 2, 8.0, 16.0, datetime('now', 'start of day', '+12 hours')),
(3, 1, 5, 3.0, 15.0, datetime('now', 'start of day', '+12 hours', '+30 minutes')),
(3, 9, 1, 89.0, 89.0, datetime('now', 'start of day', '+18 hours')),
(3, 2, 2, 5.0, 10.0, datetime('now', 'start of day', '+19 hours'));

-- 三里庵站销售记录
INSERT INTO sales_records (station_id, product_id, quantity, unit_price, total_price, sale_time) VALUES
(4, 1, 3, 3.0, 9.0, datetime('now', 'start of day', '+8 hours')),
(4, 3, 2, 12.0, 24.0, datetime('now', 'start of day', '+9 hours')),
(4, 5, 2, 8.0, 16.0, datetime('now', 'start of day', '+12 hours')),
(4, 10, 1, 25.0, 25.0, datetime('now', 'start of day', '+18 hours')),
(4, 1, 4, 3.0, 12.0, datetime('now', 'start of day', '+19 hours'));

-- 其他站点销售记录
INSERT INTO sales_records (station_id, product_id, quantity, unit_price, total_price, sale_time) VALUES
(2, 1, 3, 3.0, 9.0, datetime('now', 'start of day', '+8 hours')),
(2, 5, 2, 8.0, 16.0, datetime('now', 'start of day', '+12 hours')),
(2, 9, 1, 89.0, 89.0, datetime('now', 'start of day', '+18 hours')),
(5, 1, 4, 3.0, 12.0, datetime('now', 'start of day', '+7 hours')),
(5, 3, 2, 12.0, 24.0, datetime('now', 'start of day', '+12 hours')),
(5, 13, 3, 3.0, 9.0, datetime('now', 'start of day', '+18 hours')),
(7, 1, 3, 3.0, 9.0, datetime('now', 'start of day', '+9 hours')),
(7, 2, 2, 5.0, 10.0, datetime('now', 'start of day', '+12 hours')),
(7, 10, 1, 25.0, 25.0, datetime('now', 'start of day', '+18 hours')),
(8, 1, 2, 3.0, 6.0, datetime('now', 'start of day', '+9 hours')),
(8, 5, 1, 8.0, 8.0, datetime('now', 'start of day', '+12 hours')),
(8, 13, 2, 3.0, 6.0, datetime('now', 'start of day', '+18 hours'));

-- ============================================
-- 5. 库存记录数据 (inventory_records)
-- ============================================

-- 合肥南站库存
INSERT INTO inventory_records (station_id, product_id, quantity, record_time, note) VALUES
(1, 1, 100, datetime('now'), '初始库存'),
(1, 2, 50, datetime('now'), '初始库存'),
(1, 3, 30, datetime('now'), '初始库存'),
(1, 5, 40, datetime('now'), '初始库存'),
(1, 9, 10, datetime('now'), '初始库存'),
(1, 10, 20, datetime('now'), '初始库存'),
(1, 13, 80, datetime('now'), '初始库存');

-- 合肥站库存
INSERT INTO inventory_records (station_id, product_id, quantity, record_time, note) VALUES
(6, 1, 120, datetime('now'), '初始库存'),
(6, 2, 60, datetime('now'), '初始库存'),
(6, 3, 35, datetime('now'), '初始库存'),
(6, 5, 45, datetime('now'), '初始库存'),
(6, 6, 50, datetime('now'), '初始库存'),
(6, 9, 12, datetime('now'), '初始库存'),
(6, 10, 25, datetime('now'), '初始库存'),
(6, 13, 100, datetime('now'), '初始库存');

-- 其他站点库存
INSERT INTO inventory_records (station_id, product_id, quantity, record_time, note) VALUES
(2, 1, 80, datetime('now'), '初始库存'),
(2, 5, 30, datetime('now'), '初始库存'),
(2, 9, 8, datetime('now'), '初始库存'),
(3, 1, 90, datetime('now'), '初始库存'),
(3, 3, 25, datetime('now'), '初始库存'),
(3, 5, 35, datetime('now'), '初始库存'),
(4, 1, 70, datetime('now'), '初始库存'),
(4, 3, 20, datetime('now'), '初始库存'),
(4, 10, 15, datetime('now'), '初始库存'),
(5, 1, 60, datetime('now'), '初始库存'),
(5, 3, 18, datetime('now'), '初始库存'),
(5, 13, 50, datetime('now'), '初始库存'),
(7, 1, 50, datetime('now'), '初始库存'),
(7, 2, 30, datetime('now'), '初始库存'),
(7, 10, 12, datetime('now'), '初始库存'),
(8, 1, 40, datetime('now'), '初始库存'),
(8, 5, 20, datetime('now'), '初始库存'),
(8, 13, 40, datetime('now'), '初始库存');

-- ============================================
-- 6. 系统配置数据 (system_configs)
-- ============================================

INSERT INTO system_configs (config_key, config_value, description, updated_at) VALUES
('system_name', '合肥地铁站点业务数据洞察平台', '系统名称', datetime('now')),
('version', '1.0.0', '系统版本', datetime('now')),
('data_retention_days', '90', '数据保留天数', datetime('now')),
('peak_hour_morning_start', '07:00', '早高峰开始时间', datetime('now')),
('peak_hour_morning_end', '09:00', '早高峰结束时间', datetime('now')),
('peak_hour_evening_start', '17:00', '晚高峰开始时间', datetime('now')),
('peak_hour_evening_end', '19:00', '晚高峰结束时间', datetime('now'));

-- ============================================
-- 查询验证
-- ============================================

-- 验证站点数据
SELECT '站点总数' as metric, COUNT(*) as value FROM stations
UNION ALL
SELECT '商品总数', COUNT(*) FROM products
UNION ALL
SELECT '今日客流记录', COUNT(*) FROM passenger_records WHERE DATE(record_time) = DATE('now')
UNION ALL
SELECT '今日销售记录', COUNT(*) FROM sales_records WHERE DATE(sale_time) = DATE('now')
UNION ALL
SELECT '库存记录', COUNT(*) FROM inventory_records
UNION ALL
SELECT '系统配置', COUNT(*) FROM system_configs;
