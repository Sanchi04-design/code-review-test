def paginate(items, page, page_size):
    """Return the items on the given page. Pages start at 1."""
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]
    
