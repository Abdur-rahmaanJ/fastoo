import re

from wtforms.validators import ValidationError

# https://wtforms.readthedocs.io/en/2.3.x/validators/


def is_alpha_num_underscore(name):
    """returns whether the given name contains only alphanumeric or underscore

    Parameters
    ----------
    name : str
        to value to check for alphanumeric or underscore

    Returns
    -------
    bool
        returns ``True`` if ``name`` is alphanumeric, ``False`` otherwise
    """
    return bool(re.match(r"^[A-Za-z0-9_]+$", name))


def is_empty_str(string):
    return string.strip() == ""


def is_valid_slug(text):
    # from validators package
    slug_regex = re.compile(r"^[-a-zA-Z0-9_]+$")
    return slug_regex.match(text)


def is_valid_url(url):
    """returns whether the given string is a syntactically valid url

    Scheme optional. Host: domain, localhost, ipv4 or bracketed ipv6.
    """
    scheme = r"(?:https?|ftp)://"
    domain = r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}"
    ipv4 = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)(?:\.(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}"
    ipv6 = (
        r"(?:[0-9A-Fa-f]{1,4}:){7}[0-9A-Fa-f]{1,4}"
        r"|(?:[0-9A-Fa-f]{1,4}:){1,7}:"
        r"|::(?:[0-9A-Fa-f]{1,4}:){0,6}[0-9A-Fa-f]{1,4}"
        r"|(?:[0-9A-Fa-f]{1,4}:){1,6}:[0-9A-Fa-f]{1,4}"
    )
    host = rf"(?:{domain}|localhost|{ipv4}|\[(?:{ipv6})\])"
    port = r"(?::\d{1,5})?"
    path = r"(?:/[\w\-./~%!$&'()*+,;=:@]*)*"
    query = r"(?:\?[\w\-./~%!$&'()*+,;=:@?#]*)?"
    fragment = r"(?:#[\w\-./~%!$&'()*+,;=:@?#]*)?"
    url_regex = re.compile(rf"^(?:{scheme})?{host}{port}{path}{query}{fragment}$", re.IGNORECASE)
    return url_regex.match(url) is not None


def verify_slug(form, field):
    if not is_valid_slug(field.data):
        raise ValidationError(
            "Slugs can only contain alphabets, numbers and hyphens (-). eg. good-day-1"
        )