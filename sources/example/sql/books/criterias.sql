{% call render_criteria(criteria) %}
    {% if criteria.name == 'is_short_titled' %}
    title IS NOT NULL AND length(title) < 10
    {% elif criteria.name == 'is_common_property' %}
    title IS {год}
    {% endif %}
{% endcall %}