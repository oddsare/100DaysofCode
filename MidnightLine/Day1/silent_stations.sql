-- Silent Stations
-- sites(id, name)
-- events(site_id, status) with status 'late' or 'on_time'
-- Return every site's name and late event count, including zeros.
-- Sort by count descending, then name ascending.

-- Save with Ctrl+S and run with Ctrl+Shift+B.
-- Write your query below.

SELECT sites.name, count(events.status) AS late_count  FROM sites 
LEFT Join events on sites.id = events.site_id  AND events.status = "late"
GROUP BY sites.name 
ORDER BY  late_count DESC, sites.name ASC