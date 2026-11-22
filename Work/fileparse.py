# fileparse.py
#
# Exercise 3.3

import csv

def parser_csv(filename: str, select = None, types = None, has_header = True, delimiter=' '):
    '''
    Parse a CSV file into a list of records
    '''
    with open(filename) as f:
        rows = csv.reader(f, delimiter=delimiter)
        
        if has_header:
            # Read the files header 
            headers_all = next(rows)
            if not select:
                select = headers_all
            # we can then check if types have right format
            if not len(select) == len(types):
                raise ValueError('Select and types must be same length')
            
            idx = [i for i, name in enumerate(headers_all) if (name in select)]
            headers = [headers_all[i] for i in idx]
            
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
            except ValueError as e:
                print(f'Row {j}: {e}')
            records.append(record)
    
    return records