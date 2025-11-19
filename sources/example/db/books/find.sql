SELECT
    id,
    title
FROM books
WHERE TRUE

{% if order_by %}
ORDER BY {desc}
{% endif %}

-- if limit
LIMIT {100}
-- endif

-- if offset
OFFSET {}
-- endif

