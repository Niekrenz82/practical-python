# fileparse.py
#
# Exercise 3.3 / 3.17

import csv
import logging

log = logging.getLogger(__name__)

def parse_csv(lines, select = None, types = None, has_header = True, delimiter=','):
    '''
    Parse an iterable of CSV lines (an open file, a list of strings, ...)
    into a list of records
    '''
    # A str is iterable too, so without this check a filename would be
    # parsed character by character
    if isinstance(lines, str):
        raise TypeError('lines must be an iterable of lines (e.g. an open file), not a filename')

    rows = csv.reader(lines, delimiter=delimiter)

    if has_header:
        # Read the files header
        headers_all = next(rows)
        if not select:
            select = headers_all
        # we can then check if types have right format

        if not types is None and len(select) != len(types):
            raise ValueError('Select and types must be same length')

        # Keep the order given in select, so types line up with it
        idx = [headers_all.index(name) for name in select]
        headers = list(select)

    records = []
    for j, row_all in enumerate(rows):
        try:
            if not row_all: # Skip rows that are empty
                continue
            # Do type conversion if relevant
            if not has_header:
                idx = [i for i in range(len(row_all))]
            if types:
                row = [func(row_all[i]) for i, func in zip(idx, types)]
            else:
                row = [row_all[i] for i in idx]
            if has_header:
                record = dict(zip(headers, row))
            if not has_header:
                record = row
            records.append(record)
        except ValueError as e:
            log.warning('Couldn`t parse : %s', row_all)
            log.debug("Reasons : %s", e)

    return records