-- SQL Challenge 2 | Midnight Line Lost and Found
--
-- The railway wants to know how many items are still waiting
-- for their owners at each lost and found desk.
--
-- Tables
--   desks(id, name)
--   items(id, desk_id, description, status)
--   Possible status values are 'waiting', 'claimed' and 'donated'.
--
-- Write one query that returns each desk's name and its waiting_count.
-- Include every desk, even those with no items waiting.
-- Show the highest counts first. Break ties by desk name from A to Z.
--
-- Expected result
--   name          | waiting_count
--   North Hall    | 3
--   East Gate     | 2
--   West Plaza    | 2
--   South Exit    | 1
--   Central Booth | 0
--   River Walk    | 0
--
-- Save with Ctrl+S and run with Ctrl+Shift+B.
-- Write your query below.


SELECT desks.name, COUNT(items.status) AS waiting_count FROM desks
LEFT JOIN items on desks.id = items.desk_id AND items.status = 'waiting'
GROUP BY desks.name
ORDER BY waiting_count DESC, desks.name ASC